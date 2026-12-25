"""Read public terms into a review-only observation ledger (Python 3.10+)."""
import argparse
import html
import json
import re
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urljoin
from urllib.request import HTTPRedirectHandler, Request, build_opener

from sources import ASSETS, SOURCES

ROOT = Path(__file__).resolve().parent
FAILED = "未核实/扫描失败"
TERMS = {
    "额度线索": (
        r"(?:免费|赠送|赠额|限免|每日|每月|每周|每天|每人|每账号|每模型|每个模型|新用户|重置|额度)"
        r"[^。！？]{0,18}?\d[\d,.]*\s*(?:万|亿|次|积分|魔粒|tokens?|天|小时|点)"
        r"|\b\d[\d,.]*[kmb]? (?:free )?(?:requests?|tokens?|credits?|units?) (?:a|per) (?:day|month|week)\b"
    ),
    "绑卡": r"绑卡|绑定.{0,6}(?:卡|支付)|信用卡|银行卡|支付方式|\b(?:cards?|payment methods?|payment details)\b",
    "扣费/续费": (
        r"扣费|扣款|扣减现金|续订|续费|续充|自动.{0,12}(?:付费|计费|充值|收费|扣)|后付费|超额|按量付费|恢复收费"
        r"|\b(?:renew\w*|overages?|auto(?:matically)?[ -]?(?:recharge|top[ -]?up|bill\w*|charg\w*|pay\w*)|"
        r"paid (?:fallback|routing)|charged?|billing|billed|subscription[s]?|pay.as.you.go)\b"
    ),
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(url):
    # No credentials, cookies, redirects, or URLs supplied by a remote page.
    agent = "FreeLLM-Quota-Watch/1.0 (+https://github.com/wlkerwong-boop/free-llm-family-bucket)"
    request = Request(url, headers={"User-Agent": agent})
    with build_opener(NoRedirect).open(request, timeout=15) as response:
        body = response.read(5_000_001)
        if response.status != 200 or len(body) > 5_000_000:
            raise ValueError("unexpected response")
        return body.decode("utf-8")


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden_tag = None
        self.hidden_depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        # Ignore inactive configuration and CSS; keep public noscript fallbacks.
        attributes = dict(attrs)
        if self.hidden_tag == tag:
            self.hidden_depth += 1
        if self.hidden_tag is not None:
            return
        if tag in ("area", "base", "br", "col", "embed", "hr", "img", "input", "link",
                   "meta", "param", "source", "track", "wbr"):
            return
        if tag in ("script", "style", "template", "svg") or "hidden" in attributes:
            self.hidden_tag = tag
            self.hidden_depth = 1
        elif re.search(r"(?:^|;)\s*display\s*:\s*none\b", attributes.get("style") or "", re.I):
            self.hidden_tag = tag
            self.hidden_depth = 1

    def handle_endtag(self, tag):
        if self.hidden_tag == tag:
            self.hidden_depth -= 1
            if self.hidden_depth == 0:
                self.hidden_tag = None

    def handle_data(self, data):
        if self.hidden_tag is None:
            self.parts.append(data)


def orca_limits(raw):
    response = json.loads(raw)
    data = response["data"]
    if response["success"] is not True or data["active"] is not True:
        raise ValueError("inactive free tier")

    def limits(tiers):
        [tier] = [row for row in tiers if row["min_paid_usd"] == 0]
        if any(type(tier[key]) is not int or tier[key] <= 0 for key in ("rpm", "rpd")):
            raise ValueError("invalid limits")
        return f"rpm={tier['rpm']} rpd={tier['rpd']}"

    tiers = data["free_tier"]["tiers"]
    models = []
    for model in data["models"]:
        if model["is_free_tier"] is True and model["free_alias"].endswith("-free"):
            models.append(model["free_alias"] + " " + limits(model.get("tiers", tiers)))
    if not models:
        raise ValueError("no free models")
    return "\n".join([limits(tiers), *sorted(models)])


def page_text(provider, url, read):
    raw = read(url)
    if url == "https://api.orcarouter.ai/api/free-package/public":
        return orca_limits(raw)
    if url.endswith(".md"):
        return raw
    parser = VisibleText()
    parser.feed(raw)
    text = " ".join(parser.parts)
    for pattern in ASSETS.get(provider, ()):
        match = re.search(pattern, raw)
        if not match:
            raise ValueError("missing static document")
        url = urljoin(url, match[0])
        raw = read(url)
        # Public UI copy and numeric limits only. Do not evaluate downloaded code.
        text += " " + " ".join(re.findall(r'"([^"\n]{0,80}[一-龥][^"\n]{0,300})"', raw))
        text += " " + " ".join(re.findall(r"rpm:\d+,tpm:[\de]+", raw))
    return text


def evidence(text, patterns):
    text = re.sub(r"[^\S\n]+", " ", text)
    flat = " ".join(text.split())
    result = {}
    for label, pattern in TERMS.items():
        excerpts = {flat[max(0, m.start() - 24):m.end() + 40] for m in re.finditer(pattern, flat, re.I)}
        result[label] = sorted(excerpts)
    matches = set()
    complete = True
    for pattern in patterns:
        found = re.findall(pattern, text, re.I) or re.findall(pattern, flat, re.I)
        if not found:
            complete = False
        matches.update(found)
    if complete:
        result["额度/限制"] = sorted(matches)
    elif matches:
        result["残缺条款"] = sorted(matches)
    return result


def observe(provider, url, old, read=fetch):
    current = {}
    try:
        text = page_text(provider, url, read)
        current = evidence(text, SOURCES[provider][url])
        if "额度/限制" in current:
            if url.endswith("/free-package/public"):
                current["额度/限制"] = text.splitlines()
            return {"status": "待人工复核", "evidence": current}
        reason = "缺少额度或关键条款"
    except HTTPError as error:
        reason = f"HTTP {error.code}"
    except (OSError, HTTPException):
        reason = "连接失败"
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        reason = "页面或数据格式异常"
    failed = {"status": FAILED, "reason": reason}
    if "evidence" in old:
        failed["evidence"] = old["evidence"]
    if any(current.values()):
        failed["待核实片段"] = current
    return failed


def scan(previous, providers, read=fetch):
    active = {p["id"] for p in providers if p["status"] in ("verified", "approved", "candidate")}
    jobs = [(key, url) for key in sorted(active) for url in SOURCES[key]]

    def check(job):
        key, url = job
        return observe(key, url, previous.get(key, {}).get(url, {}), read)

    result = {key: {} for key in sorted(active)}
    with ThreadPoolExecutor(max_workers=6) as pool:
        for (key, url), observation in zip(jobs, pool.map(check, jobs)):
            result[key][url] = observation
    return result


def report(previous, result):
    alerts, failures = [], []
    for key, pages in result.items():
        for url, new in pages.items():
            old = previous.get(key, {}).get(url, {})
            if new["status"] == FAILED:
                failures.append(f"- {key} · {new['reason']} · {url}")
            if old == new:
                continue
            lines = [f"### {key} · {new['status']}", url]
            if "reason" in new:
                lines.append("**页面失效或解析异常** " + new["reason"])
                if "evidence" in new:
                    lines.append("已保留上次成功证据。")
            for field in ("evidence", "待核实片段"):
                old_terms, new_terms = old.get(field, {}), new.get(field, {})
                for label in sorted(old_terms.keys() | new_terms.keys()):
                    before = set(old_terms.get(label, []))
                    after = set(new_terms.get(label, []))
                    if before == after:
                        continue
                    lines.append(f"**{label}**" + ("（未核实）" if field != "evidence" else ""))
                    for sign, changes in (("移除", before - after), ("新增", after - before)):
                        if changes:
                            sample = " / ".join(sorted(changes)[:3])
                            safe = html.escape(sample).replace("@", "&#64;").replace("`", "&#96;")
                            lines.append(f"- {sign} <code>{safe}</code>（{len(changes)} 项）")
            alerts.append("\n\n".join(lines))
    title = "## 警报：官方条款或页面状态变化" if alerts else "## 未发现新变化"
    return "\n\n".join([
        title, "请核对额度、绑卡和扣费原文。片段仅供定位，完整差异见 scans.json。",
        f"**未核实/扫描失败 {len(failures)} 页**", "\n".join(failures), *alerts,
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--summary", type=Path)
    args = parser.parse_args()
    path = ROOT / "scans.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    result = scan(old, json.loads((ROOT / "providers.json").read_text())["providers"])
    summary = report(old, result)
    print(summary)
    if args.dry_run:
        return
    if args.summary:
        # Stay below the PR body limit even on a widespread layout change.
        if len(summary.encode()) > 60000:
            summary = summary.encode()[:59000].decode(errors="ignore") + "\n\n摘要已截断，请查看完整台账差异。"
        args.summary.write_text(summary)
    if old != result:
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        temp.replace(path)


if __name__ == "__main__":
    main()
