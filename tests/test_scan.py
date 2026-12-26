import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import scan

PRICING = "https://www.requesty.ai/pricing"
SAMPLE = "<p>200 requests per day</p><p>No credit card required</p>"


def pricing(body, old=None):
    return scan.observe("requesty", PRICING, old or {}, lambda url: body)


def ledger(record):
    return {"requesty": {PRICING: record}}


class ScanTests(unittest.TestCase):
    def test_inferaft_temporary_limits(self):
        url = "https://inferaft.com/pricing"
        promo = (
            "Sign in with Google for up to 10M DeepSeek V4.1 Flash tokens a day through Jan 8 UTC, "
            "with up to 4M in any 5 hours. Limited to the first 25,000 workspaces, "
            "subject to capacity. Standard limits resume Jan 9 UTC."
        )
        standard = "up to 5M tokens a day and up to 2M in any 5 hours, until March 30, 2027"
        for terms in (standard, promo):
            record = scan.observe("inferaft", url, {}, lambda _: terms)
            self.assertEqual(record["evidence"]["额度/限制"], [terms])
        partial = scan.observe("inferaft", url, record, lambda _: promo.split(" Limited")[0])
        self.assertEqual(partial["status"], scan.FAILED)
        self.assertEqual(partial["evidence"], record["evidence"])

    def test_html_and_noise(self):
        before = pricing(SAMPLE)
        self.assertEqual(before["evidence"]["额度/限制"], ["200 requests per day"])
        self.assertEqual(pricing(SAMPLE + "<script>Auto-renew</script>"), before)
        self.assertEqual(pricing(SAMPLE.replace("200", "<b>200</b>")), before)

    def test_report_quota_and_billing(self):
        updated = pricing("<p>50 requests per day</p>Card required. Overages automatically charged.")
        report = scan.report(ledger(pricing(SAMPLE)), ledger(updated))
        for phrase in ("移除", "200 requests", "新增", "50 requests", "绑卡", "扣费/续费", "charged"):
            self.assertIn(phrase, report)

    def test_chinese_terms(self):
        url = next(iter(scan.SOURCES["tencent-tokenhub"]))
        page = "新用户免费体验额度 60万 Tokens。需要绑定银行卡，到期自动续费。"
        record = scan.observe("tencent-tokenhub", url, {}, lambda _: page)
        for label in ("绑卡", "扣费/续费", "额度/限制"):
            self.assertTrue(record["evidence"][label])

    def test_parse_failure_retains_evidence_even_after_retries(self):
        before = pricing(SAMPLE)
        broken = pricing("<p>绑卡后自动扣费</p>", before)
        self.assertEqual(scan.FAILED, broken["status"])
        self.assertEqual(before["evidence"], broken["evidence"])
        self.assertIn("自动扣费", scan.report(ledger(before), ledger(broken)))
        again = pricing("Loading", broken)
        self.assertEqual(again["evidence"], before["evidence"])
        self.assertEqual(again, pricing("Loading", again))
        self.assertEqual(before, pricing(SAMPLE, again))

    def test_http_failure_isolated_and_inactive_skipped(self):
        def read(url):
            if url == PRICING:
                raise HTTPError(url, 404, "gone", {}, None)
            return SAMPLE

        rows = [{"id": "requesty", "status": "approved"}, {"id": "removed", "status": "rejected"}]
        old = ledger(pricing(SAMPLE))
        new = scan.scan(old, rows, read)
        self.assertNotIn("removed", new)
        self.assertEqual(new["requesty"][PRICING]["evidence"], old["requesty"][PRICING]["evidence"])
        self.assertIn("HTTP 404", scan.report(old, new))
        self.assertIn("evidence", new["requesty"]["https://www.requesty.ai/free-models"])

    def test_free_tier_only(self):
        url = "https://api.orcarouter.ai/api/free-package/public"
        tier = {"min_paid_usd": 0, "rpm": 10, "rpd": 50}
        data = {
            "active": True,
            "free_tier": {"tiers": [tier, {"min_paid_usd": 20, "rpm": 100, "rpd": 500}]},
            "models": [{"free_alias": "example-free", "is_free_tier": True}],
        }

        def read(_):
            return json.dumps({"success": True, "data": data})

        first = scan.observe("orcarouter", url, {}, read)
        self.assertIn("rpm=10 rpd=50", first["evidence"]["额度/限制"])
        self.assertNotIn("500", str(first))
        tier["rpd"] = None
        bad = scan.observe("orcarouter", url, first, read)
        self.assertEqual(bad["status"], scan.FAILED)
        self.assertEqual(first["evidence"], bad["evidence"])

    def test_static_assets_never_follow_foreign_host(self):
        url = next(iter(scan.SOURCES["dots"]))
        pages = {
            url: '<script src="https://other.invalid/platform/assets/index-abc.js"></script>',
            "https://dots.ai/platform/assets/index-abc.js": '"assets/ApiDocsPage-abc.js"',
            "https://dots.ai/platform/assets/ApiDocsPage-abc.js":
                'const limit={rpm:60,tpm:15e5}; "当前免费体验，恢复收费前提前告知"',
        }
        record = scan.observe("dots", url, {}, pages.__getitem__)
        self.assertIn("rpm:60,tpm:15e5", record["evidence"]["额度/限制"])

    def test_sources_cover_active_providers(self):
        rows = json.loads((scan.ROOT / "providers.json").read_text())["providers"]
        for row in rows:
            if row["status"] in ("verified", "approved", "candidate"):
                self.assertTrue(scan.SOURCES[row["id"]])
                for url in scan.SOURCES[row["id"]]:
                    self.assertTrue(url.startswith("https://"))
                    self.assertNotIn("completions", url)

    def test_dry_run_and_repeat_write(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(scan, "ROOT", Path(tmp)):
            (scan.ROOT / "providers.json").write_text('{"providers":[]}')
            target = scan.ROOT / "scans.json"
            report = scan.ROOT / "summary.md"
            args = ["scan.py", "--summary", str(report)]
            with patch.object(scan, "scan", return_value=ledger(pricing(SAMPLE))), redirect_stdout(io.StringIO()):
                with patch("sys.argv", args + ["--dry-run"]):
                    scan.main()
                self.assertFalse(target.exists())
                self.assertFalse(report.exists())
                with patch("sys.argv", args):
                    scan.main()
                    self.assertIn("警报", report.read_text())
                    stamp = target.stat().st_mtime_ns
                    scan.main()
                    self.assertEqual(stamp, target.stat().st_mtime_ns)
                    self.assertIn("未发现新变化", report.read_text())

    def test_markdown_table_and_incomplete_terms(self):
        url = "https://docs.requesty.ai/features/free-models.md"
        row = "| New organizations | 200 | 20 |"
        full = row + "\nRequests return a rate limit error until the window resets."
        old = scan.observe("requesty", url, {}, lambda _: full)
        self.assertIn("New organizations | 200 | 20", old["evidence"]["额度/限制"])
        partial = scan.observe("requesty", url, old, lambda _: row.replace("200", "100"))
        self.assertEqual(scan.FAILED, partial["status"])
        self.assertEqual(old["evidence"], partial["evidence"])
        self.assertIn("100", str(partial["待核实片段"]))

    def test_timeout_retains_last_observation(self):
        def timeout(url):
            raise TimeoutError()

        previous = pricing(SAMPLE)
        current = scan.observe("requesty", PRICING, previous, timeout)
        self.assertEqual(current["reason"], "连接失败")
        self.assertEqual(current["evidence"], previous["evidence"])

    def test_external_markup_is_escaped(self):
        current = pricing(SAMPLE + "&lt;img src=x&gt; @example")
        summary = scan.report({}, ledger(current))
        self.assertNotIn("<img", summary)
        self.assertNotIn("@example", summary)

    def test_qiniu_full_deadline_changes_with_unchanged_faq(self):
        url = next(iter(scan.SOURCES["qiniu-conatus"]))
        page = (
            "<p>每日 1 亿 Token 免费额度，额度用尽后直接报错</p>"
            "<span>结束</span><time>2026 年 12 月 31 日 23:59</time>"
            "<p>至 12 月 31 日推出</p>"
        )
        old = scan.observe("qiniu-conatus", url, {}, lambda _: page)
        new = scan.observe("qiniu-conatus", url, old, lambda _: page.replace("23:59", "16:00"))
        self.assertIn("结束 2026 年 12 月 31 日 16:00", new["evidence"]["额度/限制"])
        self.assertNotEqual(old, new)

    def test_hidden_configuration_excluded_from_evidence(self):
        markup = (
            '<div hidden><div>card required</div>automatic billing</div>'
            '<div style="display: none">New subscription</div>'
            '<template>payment method required</template>'
            '<svg><text>Auto top-up</text></svg><input hidden>'
        )
        self.assertEqual(pricing(markup + SAMPLE), pricing(SAMPLE))
        self.assertEqual(pricing("<noscript>" + SAMPLE + "</noscript>"), pricing(SAMPLE))

    def test_summary_includes_removed_unverified_excerpt(self):
        first_failure = pricing("绑卡后自动扣费")
        next_failure = pricing("Loading", first_failure)
        summary = scan.report(ledger(first_failure), ledger(next_failure))
        self.assertIn("移除", summary)
        self.assertIn("绑卡后自动扣费", summary)
