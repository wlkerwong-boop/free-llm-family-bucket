"""Reviewed public GET targets and required quota evidence. No inference endpoints."""

# Each regex must still match. A layout change or missing clause needs human review.
SOURCES = {
    "qiniu-conatus": {
        "https://www.qiniu.com/ai/free-models/conatus-2026": [
            r"每日\s*[\d.]+\s*[万亿]\s*Token\s*免费额度", r"额度用尽后.{0,20}报错",
            r"结束\s+\d{4}\s*年\s*\d+\s*月\s*\d+\s*日\s*\d{2}:\d{2}",
        ],
    },
    "tencent-tokenhub": {
        "https://cloud.tencent.com/product/tokenhub": [r"新用户免费体验额度\s*[\d.]+万\s*Tokens"],
    },
    "agnes": {
        "https://wiki.agnes-ai.cn/zh-Hans/docs/faqs": [
            r"核心 AI 模型.{0,30}免费使用", r"免费用户受.{0,35}限制",
        ],
    },
    "zhipu-bigmodel": {
        "https://docs.bigmodel.cn/cn/guide/start/pricing.md": [r"GLM-4\.7-Flash \|[^\n]{1,140}"],
    },
    "amd-radeon": {
        "https://amd-aim.github.io/radeon-cloud-docs/guides/token-factory/": [
            r"Token Factory is free.{0,45}", r"A daily usage cap.{1,90}UTC\+8\)",
        ],
        "https://amd-aim.github.io/radeon-cloud-docs/api/rate-limits/": [
            r"\d+, on a \d+-second sliding window",
        ],
    },
    "modelscope": {
        "https://modelscope.cn/docs/magicube/intro.md": [
            r"基础额度.{1,100}魔粒/日", r"绑定增额.{1,100}魔粒/日",
        ],
        "https://modelscope.cn/docs/model-service/API-Inference/limits.md": [
            r"魔粒扣减分为.{1,120}魔粒/次",
        ],
    },
    "aliyun-bailian": {
        "https://help.aliyun.com/zh/model-studio/new-free-quota": [
            r"免费额度的有效期为\s*\d+\s*天", r"免费额度用完即停",
            r"通常为\s*\d+\s*万\s*Token",
        ],
    },
    "baidu-qianfan": {
        "https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg": [
            r"首次开通千帆.{0,40}免费使用额度", r"[a-z][a-z0-9.-]+ \d+万 \d+个月",
        ],
    },
    "xfyun-spark-x26": {"https://maas.xfyun.cn/": [r"\d+\s*亿\s*tokens"]},
    "intern-ai": {
        "https://intern-ai.org.cn/": [r"每月.{0,40}\d+\s*万"],
        "https://discovery.intern-ai.org.cn/token-plan/": [r"每月免费基础包.{0,40}停止发放"],
    },
    "sensenova": {
        "https://www.sensenova.cn/token-plan": [r"Free · 公测.{0,24}¥\s*[\d.]+\s*/月"],
    },
    "meituan-longcat": {
        "https://longcat.chat/platform/docs/zh/api-pay-as-you-go": [r"赠送额度优先.{1,25}扣减"],
        "https://longcat.chat/platform/private/zh/": [
            r"免费服务：.{1,75}部分服务", r"余额不足时.{0,16}停止服务",
        ],
        "https://longcat.chat/platform/docs/zh/faq": [r"每日.{0,40}\d+\s*万"],
    },
    "scnet": {
        "https://www.scnet.cn/home/subject/maas/index.html": [
            r"免费领\s*\d+万\s*Tokens", r"赠送 token 优先使用.{0,35}余额",
            r"\d+年\d+月\d+日 \d+:\d+ – \d+年\d+月\d+日 \d+:\d+",
        ],
    },
    "inferaft": {
        "https://inferaft.com/pricing": [
            r"up to [\d.]+M tokens a day.{1,120}until [A-Za-z]+ \d+, \d{4}"
            r"|Sign in with Google for up to [\d.]+M .{1,60} tokens a day through [A-Za-z]+ \d+ UTC,"
            r" with up to [\d.]+M in any \d+ hours\. Limited to the first [\d,]+ workspaces,"
            r" subject to capacity\. Standard limits resume [A-Za-z]+ \d+ UTC\.",
        ],
    },
    "modelbest": {"https://platform.modelbest.cn/": [r"新用户注册即送\s*\d+\s*积分"]},
    "chinamobile-moma": {
        "https://saas.ecloud.10086.cn/ec/": [r"MoMA[^。]{0,30}免费.{0,15}\d+万"],
        "https://ecloud.10086.cn/portal/product/MaaS": [r"免费.{0,36}\d+\s*万"],
    },
    "requesty": {
        "https://www.requesty.ai/free-models": [r"\d+ (?:free )?requests per day"],
        "https://www.requesty.ai/pricing": [r"\d+ requests per day"],
        "https://docs.requesty.ai/features/free-models.md": [
            r"New organizations \| [\d,]+ \| [\d,]+", r"return a rate limit error.{0,40}resets",
        ],
        "https://docs.requesty.ai/features/billing.md": [r"Auto top-up needs a card"],
    },
    "bazaarlink": {
        "https://bazaarlink.ai/free": [
            r"No credit: \d+ RPM and \d+ weighted units/day", r"resets at [\d:]+ UTC",
            r"Concurrent free requests per account: \d+",
        ],
        "https://bazaarlink.ai/en/docs": [
            r"Daily request budget \d+ / day", r"Without balance.{0,60}429",
        ],
    },
    "orcarouter": {
        "https://www.orcarouter.ai/offers": [r"Free AI models do not expire.{0,80}lineup"],
        "https://docs.orcarouter.ai/routing/free-models.md": [
            r"never touches your wallet", r"rolls at `[\d:]+` UTC",
        ],
        "https://api.orcarouter.ai/api/free-package/public": [r"rpm=\d+ rpd=\d+"],
    },
    "dots": {"https://dots.ai/platform/docs": [
        r"当前免费体验.{1,55}提前告知", r"rpm:\d+,tpm:[\de]+",
    ]},
}

# Only these same-origin static assets, never execute JS.
ASSETS = {
    "dots": (r'/platform/assets/index-[\w-]+\.js', r'ApiDocsPage-[\w-]+\.js'),
    "modelbest": (r'/console/assets/index-[\w-]+\.js',),
}
