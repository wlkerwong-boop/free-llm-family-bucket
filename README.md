# 薅羊毛之免费 tokens

AI 助手干活要消耗一种叫 tokens 的东西，相当于油。这个仓库教你把各厂商免费送的 tokens 领到自己账号里，再装一个自动换线小软件，把「钥匙」填进你自己的 AI 助手——**Hermes、WorkBuddy，或者其他能接大模型的 agent 都行**——助手干活就先烧免费的油，一家限流自动换下一家。**按本文把防扣费设置开好（不绑卡、不开按量付费、百炼开「用完即停」、千帆确认后付费未开通）之后，使用前仍须确认具体模型有剩余免费额度。**

资料整理日期：2026-12-24。仓库记录了 14 家实测、3 家官网条款转正（未实测）和 3 家未核实，最近一次接入实测为 2026-12-22。实测表示当时的账号和模型表现，额度按记录当时的规则或控制台展示；未列明的限流、截止日及模型当前可用性以官方页和控制台为准。金山云星流赠额及防扣费设置未核实。

机器可读版数据在 [`providers.json`](providers.json)（每家的额度、入口、接入地址、实测日期），做清单/工具的朋友可以直接引用。本仓库以 MIT 许可证开源（见 [LICENSE](LICENSE)），欢迎提 Issue 补充新额度、纠正过期信息。

## 先说清：这些免费模型是什么水平

免得误会，丑话说在前头：**这里领到的都是各家的「小杯」模型**（带 Flash 的那种，大致相当于 GPT-4o-mini、Claude Haiku 的水平；少数几个如 Kimi K3.1 Pro、Qwen4-Max 算中杯，强一截）。它们**不是** GPT-6、Claude Opus 那种大杯旗舰。

- **够用的活**：汇总、起草、翻译、分类、跑定时任务、agent 日常跑腿——这些活本来用小杯模型就在干，换免费的，质量基本不降，钱省下来。
- **不够用的活**：复杂推理、写难代码、做架构设计——这类活请继续用你付费的大模型，别指望免费小杯顶上。
- **推荐分工**：杂活走免费池（这套工具干的就是这个），难活留给大模型。把免费额度当「日常油」，别当「赛车油」。

## 三步上手

1. **逐个注册领额度**（约 40 分钟）
2. **装自动换线软件**（约 10 分钟）
3. **接进你的 AI 助手**（约 5 分钟）

---

## 第一步：逐个注册领额度

常见流程（实名要求以各平台为准）：注册 → 实名（身份证/人脸，自己操作）→ 建一个 API Key → 把 Key 存好（只存自己电脑，不要发给任何人）。

### 1. 七牛云 Conatus — 每日 1 亿 Token

- 额度：实名未充值每日 1 亿 Token 免费（输入输出合计，同账号共享，每日 0 点重置），活动至 **2026-12-31**
- 入口：https://www.qiniu.com/ai/free-models/conatus-2026
- 接入：BaseURL `https://api.qnaigc.com/v1`，模型 `qiniu/conatus-free`
- 注意：限流较重，适合后台任务；`qiniu/conatus-free` 只消耗活动额度，用完报错；其他模型可能产生按量费用
- 顺带消息：七牛模型广场另有 Nemotron 3 Ultra 免费版。维护者 2026-12-20 至 12-21 两天实测：调用一直返回上游不可用（502），一次都没调通，所以暂时不写进接入说明；等它调通、测过工具调用再补

### 2. 腾讯云 TokenHub — 34 个模型各 100 万

- 额度：34 个模型各 100 万 Token，主账号每模型限领一次，领取截止 **2026-12-31**；已领有效期以控制台为准
- 入口：https://console.cloud.tencent.com/tokenhub
- 接入：BaseURL `https://tokenhub.tencentmaas.com/v1`（国内站），模型 `deepseek-v4.1-flash`、`glm-5.3-flash` 等
- 红线：不要开通后付费/按量计费

### 3. Agnes AI — 免费速率动态调整

- 额度：`agnes-3.0-flash` 免费（厂商称核心模型无限期免费，免费速率动态调整），2026-12-18 实测未遇限流
- 入口：https://platform.agnes-ai.cn
- 接入：BaseURL `https://api.agnes-ai.cn/v1`，模型 `agnes-3.0-flash`
- 需要实名

### 4. 智谱 BigModel — Flash 免费模型

- 额度：`glm-4.7-flash` 免费（2026-12-18 实测确认，输入输出均 0 元，并发 1，限流重）
- 入口：https://open.bigmodel.cn
- 接入：BaseURL `https://open.bigmodel.cn/api/paas/v4`，模型 `glm-4.7-flash`

### 5. AMD Radeon Token Factory — 每日免费额度（点数制）

- 额度：每日免费额度按点数（pts）发放、以控制台显示为准，北京时间零点重置；官方文档列出的账户级限流是每分钟 20 次（60 秒滑动窗口，另有每 Key 30 次/分钟的平台准入限制，实际以更严的账户级为准）
- 入口：https://developer.amd.com.cn/radeon/tokenfactory
- 接入：BaseURL `https://developer.amd.com.cn/radeon/api/v1`，模型 `DeepSeek-V4-Flash`

### 6. 魔搭 ModelScope — 每日 250 魔粒（2026-12-19 实测账号就绪）

- 额度：每日登录送 200 魔粒，绑定阿里云账号再 +50，当日有效，逾期清零；标准档 1 魔粒/次，约等于每天 250 次调用
- 门槛：魔搭账号须绑定一个已实名的阿里云账号，邮箱须验证
- 入口：https://modelscope.cn ，令牌在 https://modelscope.cn/my/settings/token 建（选细粒度令牌，只给调用推理 API 的权限）
- 接入：BaseURL `https://api-inference.modelscope.cn/v1`，模型 `Qwen/Qwen3.8-27B`，令牌当 API Key 用
- 小提醒：魔粒靠每日登录发放，可以让你的 AI 助手每天自动登录领一次

### 7. 阿里云百炼 — 新人 60 多个模型各 100 万（2026-12-19 实测）

- 额度：首次开通自动发放 60 多个模型各 100 万免费 tokens（以控制台实际为准），有效期约 90 天（从开通日起算、按模型各算）
- 门槛：阿里云账号须实名；只在华北2（北京）地域生效，控制台先切地域
- 入口：https://bailian.console.aliyun.com ，开通后到 API Key 页建 `sk-` 开头的 Key
- 接入：BaseURL `https://dashscope.aliyuncs.com/compatible-mode/v1`，模型填控制台免费额度页带蓝色额度条的（如 `kimi-k3.1-pro`、`qwen4-max`）
- ⚠️ 重要：开通后立刻打开「免费额度用完即停」开关（默认关）——不开的话，免费额度用完会自动转按量扣费
- ⚠️ 模型 ID 坑：`deepseek-v4.1-flash-1017`、`deepseek-v4-pro`、`kimi-k3` 等模型的免费额度已于 2026-11-15 下架，调用可能产生费用。填模型 ID 前，先在控制台免费额度页确认该模型有额度条

### 8. 百度千帆 — 首次开通送 100 万（2026-12-19 实测）

- 额度：首次开通自动发免费额度，实测可用模型 `ernie-light-dt-1.0` 送 100 万 tokens，实测账号有效期到 2027-03-19，其他账号以控制台为准。[官方新用户清单](https://cloud.baidu.com/doc/qianfan/s/Imi2rpirg)未列该实测 ID，当前新户可领性未核实
- 门槛：百度智能云账号开通千帆后在[控制台](https://console.bce.baidu.com/qianfan/overview)建 API Key
- 接入：BaseURL `https://qianfan.baidubce.com/v2`，模型 `ernie-light-dt-1.0`。`ernie-5.5-flash-preview` 工具调用实测未通过，已排除
- ⚠️ 注意：千帆没有「用完即停」开关——后付费保持关闭、盯着用量别超，超了可能扣费

### 9. 科大讯飞星火 Spark-X2.6 — 新用户送 10 亿（2026-12-19 实测）

- 额度：新用户免费领 10 亿 tokens，每人限领一次，领取后 31 天内有效（我们 2026-12-19 领取、到 2027-01-19）
- 门槛：讯飞星辰 MaaS 账号须实名；领取时先建 API Key 绑定额度
- 入口：https://maas.xfyun.cn/ ，模型广场找 Spark-X2.6 点「立即领取」
- 接入：BaseURL `https://maas-api.cn-huabei-1.xf-yun.com/v2`，模型 `spark-x2.6`
- 实测：工具调用 8/8、本轮未遇限流，中文写作干净；推理型偏慢（一篇改写约 20 秒），适合写作与日常、不适合抢速度的活
- 放心项：领取须知写明额度用完或到期后服务自动停用，不会自动转按量扣费（后付费不开就不会扣）

### 10. 书生 Intern AI — 每月入/出各 9000 万（2026-12-21 实测）

- 额度：免费流控每月输入 9000 万 + 输出 9000 万 tokens（按月重置），每分钟 30 次请求、30 万 tokens
- 入口：https://intern-ai.org.cn/ ，注册后在控制台建 Key
- 接入：BaseURL `https://chat.intern-ai.org.cn/api/v1`，模型 `intern-s2`
- 注意：思考默认开、回复偏慢，适合后台批处理；工具调用 7/8（补日期后 8/8），写作未通过。原入口 2027-01-26 起停用，须在此前迁到[书生·端砚](https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0)重新取 Key。[端砚公告](https://discovery.intern-ai.org.cn/token-plan/)称 2026 年 12 月起停止发放每月免费基础包，迁移后免费额度未核实，确认前停用

### 11. 商汤 SenseNova — 公测免费积分池（2026-12-21 实测）

- 额度：Free 公测版 ¥0/月，通用积分池每 5 小时 12 万、每周 120 万积分（控制台实测，公测结束时间未公布）
- 门槛：新账号须注册邀请码——先填官方内测申请问卷，收到邀请码邮件后再注册建 Key（我们 2026-12-21 申请当天收到）
- 入口：https://www.sensenova.cn/token-plan
- 接入：BaseURL `https://token.sensenova.cn/v1`，实测模型 `sensenova-6.8-flash`。2026-12-24 官网展示 SenseNova 6.9 Flash 和 SenseNova U1.6 Lite，接入前请核对控制台的可用模型 ID
- 注意：推理较重，调用时 max_tokens 留足（建议 4096 以上），不然正文可能被思考吃空

### 12. 美团 LongCat — 实名送 1000 万 + 每日 500 万（2026-12-21 实测）

- 额度：实名赠 1000 万 tokens（30 天有效）；LongCat-2.6-Flash-Preview 另有每日 500 万免费额度（北京时间 0 点重置）
- 入口：https://longcat.chat/ ，实名后在控制台建 Key
- 接入：BaseURL `https://api.longcat.chat/openai/v1`，模型 `LongCat-2.6-Flash-Preview`
- 放心项：预充值制、余额为 0 时额度用完自动停，不绑卡不会扣费（别充值）

### 13. 国家超算互联网 SCNet — 新客送 1000 万（2026-12-21 实测）

- 额度：新客注册送 1000 万 tokens（实测 GLM-5.3-Flash，实际模型以到账为准，到账后 30 天有效），注册截止 **2026-12-31**
- 入口：https://www.scnet.cn/home/subject/maas/index.html
- 接入：BaseURL `https://api.scnet.cn/api/llm/v1`，模型 `GLM-5.3-Flash`
- ⚠️ 重要：官方明示赠额用完后自动扣现金余额——绝不充值、盯着用量、用完前停用。另有新客 0.1 元首单包（6 款模型每账号限购一次、30 天有效），愿不愿意花这 0.1 元自己定，买了同样守「用完前停用」；首单包须用它专属的 Key 调用，别和免费包的 Key 混用

### 14. Inferaft — 每日免费 500 万（2026-12-22 实测）

- 额度：DeepSeek V4.1 Flash 每天免费 500 万 tokens（入+出合计，00:00 UTC 即北京时间 08:00 重置），[官方价格页](https://inferaft.com/pricing)另列任意 5 小时最多 200 万 tokens，无需套餐或绑卡，至 2027-03-30
- 入口：https://inferaft.com/ ，Google 登录注册
- 接入：BaseURL `https://inferaft.com/v1`，模型 `deepseek-v4.1-flash`
- 实测：2026-12-22 探针 8/8、小任务 2/2、费用 $0，已入维护者 Hermes 快链第 4 位观察
- ⚠️ 绝不订阅套餐（自动续费）、绝不充值；数据训练/留存条款未核清，只放非敏感的活；免费档 2 并发、忙时排队

### 官网条款转正（3 家，2026-12-24 核查，均未接入实测）

以下仅适用**零余额、不绑卡、不充值、不开订阅和自动充值、关闭付费回退**的免费路径。不要直接加入默认换线链。每次使用前核对免费模型 ID、剩余额度和扣费开关；无法确认就停用。聚合平台只放非敏感内容。

| 平台 | 免费额度与领取 | 超限和限制 |
| --- | --- | --- |
| [Requesty](https://www.requesty.ai/free-models) | 注册免费账号建 Key，新组织每日 200 次、20 RPM，所有免费模型共享，每日重置时刻未核实。免费层不过期，模型轮换 | [免费直连超限报错](https://docs.requesty.ai/features/free-models.md)，没有只走免费的全局锁。仅选目录免费 ID，避开 Training Permitted，按 Key 关闭日志，禁用混合付费策略和[自动充值](https://docs.requesty.ai/features/billing.md) |
| [BazaarLink](https://bazaarlink.ai/free) | 注册取免费 Key，免费模型共享每日 60 加权单位，长输入耗更多，UTC 00:00 重置，10 RPM、并发 2，另有 IP 限制，截止日未核实 | 零余额超限返回 429。**有余额且回退开启会转付费**，在 Key 设置关闭并发送 `X-Free-Fallback: false`。按[文档](https://bazaarlink.ai/en/docs)核对当日目录，`:free` 只是别名，优先开 ZDR 零留存 Key |
| [OrcaRouter](https://www.orcarouter.ai/offers) | 注册后工作区所有者绑定有历史的 GitHub，最低账号年龄未核实。[零充值档](https://api.orcarouter.ai/api/free-package/public)每日 50 次、10 RPM，固定窗口，UTC 00:00 重置 | 仅用[目录零价且带 -free 的模型](https://docs.orcarouter.ai/routing/free-models.md)，在名单内有效，去掉后缀即计费。超速 429，单次提示长度上限未公开，超长 400。跳过需卡的合作优惠，上游按各自条款 |

### 未核实（3 家，暂不接入）

- [面壁 ModelBest](https://platform.modelbest.cn/) 登录文案称新用户注册送 100 积分，另有绑卡和自动续充配置。MiniCPM-V-4.7 与 MiniCPM-OCR 限免、周期、有效期、限速及扣费条件未核实。
- [中国移动 MoMA](https://saas.ecloud.10086.cn/ec/) 的模型专区与 AI Store 免费体验专区分列，原 MaaS 入口多次连接中断，新户免费体验、领取、限速、有效期和扣费条件均未核实。
- [点点 AI](https://dots.ai/platform/docs) 公布 `dots3-note-prev` 当前免费，恢复收费前提前告知，每 Key 默认 60 RPM、150 万 TPM。手机号验证码或小红书扫码登录，支持工具调用，鉴权头 `api-key`。总量、重置、有效期、绑卡和自动扣费未核实。

已撤下（历史记录）：Nebius Token Factory 必须绑卡才行；NVIDIA NIM 免费条款写明内容用于改进模型且仅限测试评估；ScaleDown 免费的是分类/抽取/摘要等专用小模型，不是能聊天的通用模型；Inferbase 免费托管只试用 10 天，之后要先买 $10 才续；Vercel AI Gateway 的 $5/月免费额度须绑卡验证；Hackrouter 官方明示大陆不可用；JetBrains Junie Lite 与 Cline 的免费模型都只能在自家编程工具里用、不开放 API 调用，接不进 agent；IteraCompute 免费活动已结束；Openference 免费模型须先充至少 $1 余额；阿里云百炼国际站开通疑须绑支付方式且与国内百炼重复。

---

## 第二步：装自动换线软件 FreeLLMAPI

开源免费（MIT）：https://github.com/tashfeenahmed/freellmapi

装好 Docker（Windows/Mac 用 Docker Desktop，Mac 也可用 colima），运行：

```bash
docker run -d --name freellmapi --restart unless-stopped \
  -p 127.0.0.1:3001:3001 \
  -e ENCRYPTION_KEY=$(openssl rand -hex 32) \
  -v freellmapi-data:/data \
  ghcr.io/tashfeenahmed/freellmapi:latest
```

打开 http://127.0.0.1:3001 完成首次设置（页面会给 setup code），把第一步的 Key 逐个填进 custom endpoint（地址和模型照上面抄）。

建两条换线链（限流/报错自动换下一家）：

- **高峰链 auto:peak**（后台批处理，先烧快到期的）：七牛 → 魔搭 → AMD → Agnes → 智谱 → TokenHub → 讯飞
- **交互链 auto:interactive**（日常对话，稳字当头）：魔搭 → Agnes → TokenHub → 讯飞

使用默认链前，逐家确认免费额度和用尽后的计费方式。**百炼和千帆先别放进默认链**，确认防扣费设置后再作为进阶可选加到链尾：

- **百炼**：先在控制台把「免费额度用完即停」批量开启（默认关），并确认你填的模型 ID 在免费额度页有额度条（`deepseek-v4.1-flash-1017` 等模型的新用户免费额度已下架），再加进链
- **千帆**：没有「用完即停」开关，先确认「按量后付费」未开通、余额为 0，并盯着用量（用到八成报警、九成五停用），再加进链

（顺序是参考：把快到期的排前面先烧掉、把稳定的排前面保体验，按你领到的家数增减即可。）

## 第三步：接进你的 AI 助手

任何支持 OpenAI 兼容接口的 agent（Hermes、WorkBuddy、OpenClaw 等），把 provider 指向本地换线软件：

```yaml
base_url: http://127.0.0.1:3001/v1
api_key: YOUR_FREELLMAPI_KEY
model: auto:peak        # 或 auto:interactive
```

没有 agent 的朋友，也可以直接用各家 BaseURL + Key，在任何 OpenAI 兼容客户端里用。

---

## 一套账号走天下

各平台用同一个邮箱、同一套自己管好的密码注册最省事。账号不要共用给别人（易被风控封号），每人领自己的。

## 红线

- 不绑卡
- 不开按量计费 / 后付费
- 实名（身份证/人脸）自己操作
- API Key 只存自己电脑，不发给任何人
- 免费政策厂商可调整，额度数字以官方页为准
- 免费层数据条款各家不同，敏感内容别送免费层

## 每日免费额度核查

[工作流](.github/workflows/quota.yml)合入默认分支后每天 UTC 01:17（北京时间 09:17）运行，也可在 Actions → 每日免费额度核查 → Run workflow 选择默认分支。上线前确认 Settings → Actions → General 允许 GitHub Actions 创建 PR，且允许工作流使用已固定版本的两个 Action。任务只申请写入仓库分支和 PR 的权限，使用内置 GitHub 令牌。

在仓库根目录使用 Python 3.10+ 标准库运行：

```bash
python3 -B -m unittest discover -s tests -v
python3 -B scan.py --dry-run
python3 -B scan.py --summary /tmp/quota-report.md
```

第二条只打印差异，第三条写入本地[扫描台账](scans.json)和摘要。扫描按 [providers.json](providers.json) 的 verified、approved、candidate 选择厂商，仅匿名 GET [固定官方来源](sources.py)的公开页面、文档、静态文案和 OrcaRouter 免费档元数据，不登录、不执行网页脚本、不使用厂商密钥、不调用推理。新增厂商时同步补来源、匹配规则和离线样本。

- **看告警**：摘要和 PR 显示额度、绑卡、扣费/续费片段的增删以及失效页面。只比较规则命中的原文，关键词也会命中否定句或付费档。页面未公开、动态加载、改版、网络错误等会标「未核实/扫描失败」，保留上次成功证据。即使无新变化也要查看摘要中的持续失败项；扫描无法确认账号实际余额或未命中的条款。
- **审核合并**：有变化时创建或更新 `automation/quota-ledger` 到默认分支的 PR，只提交扫描台账，内容相同不建空 PR。逐页打开原文核对各档、日期、模型及超限行为，按红线处理，证据不足标未核实。确认观察记录后人工合并。人工结论、实测日期与默认链由维护者单独审核更新；自动化不会转正、改接入配置或合并 PR。不要在机器人分支手改，下一次扫描会刷新它。
- **停用**：Actions → 每日免费额度核查 → 右上角菜单 → Disable workflow；有运行中的任务时另行取消。已有审核 PR 可手动关闭。

## 进阶资源

- https://github.com/nejib1/Free-LLM — 国外免费 provider 目录
- https://github.com/pacocartones/free-llm-api-hub — 持续核验的免费额度数据集
- https://github.com/guihuashaoxiang/FreeLLM-API-KeyHub — 国内免费额度与活动汇总
