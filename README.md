# 薅羊毛之免费 tokens

AI 助手干活要消耗一种叫 tokens 的东西，相当于油。这个仓库教你把各厂商免费送的 tokens 领到自己账号里，再装一个自动换线小软件，把「钥匙」填进你自己的 AI 助手——**Hermes、WorkBuddy，或者其他能接大模型的 agent 都行**——助手干活就先烧免费的油，一家限流自动换下一家。**不用付费、不用绑卡。**

数据核实日期：2026-12-19（额度为厂商公开规则，可能调整，以官方页为准）。本清单由「免费 tokens 猎手」每日扫描维护：新免费额度出现会自动加进来，过期的会撤下；当前实测 7 家（魔搭、百炼为 2026-12-19 新增），下面的家数会随更新变化。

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

每家流程都一样：注册 → 实名（身份证/人脸，自己操作）→ 建一个 API Key → 把 Key 存好（只存自己电脑，不要发给任何人）。

### 1. 七牛云 Conatus — 每日 1 亿 Token

- 额度：实名后每日 1 亿 Token 免费（每日 0 点重置），活动至 **2026-12-31**；新用户另有 300 万全模型包（3 个月）+ 实名奖励 200 万（1 年）
- 入口：https://www.qiniu.com/ai/free-models/conatus-2026
- 接入：BaseURL `https://api.qnaigc.com/v1`，模型 `qiniu/conatus-free`
- 注意：限流较重，适合后台任务；资源包用完会自动转按量扣费，只调 `conatus-free` 不扣包，余额为 0 时别超包使用

### 2. 腾讯云 TokenHub — 34 个模型各 100 万

- 额度：34 个模型各 100 万 Token，有效期 1 年，**2026-12-31 前**开通领取
- 入口：https://console.cloud.tencent.com/tokenhub
- 接入：BaseURL `https://tokenhub.tencentmaas.com/v1`（国内站），模型 `deepseek-v4.1-flash`、`glm-5.3-flash` 等
- 红线：不要开通后付费/按量计费

### 3. Agnes AI — 免费且最干净

- 额度：`agnes-3.0-flash` 免费（厂商称核心模型无限期免费，免费速率动态调整），实测 0 限流
- 入口：https://platform.agnes-ai.cn
- 接入：BaseURL `https://api.agnes-ai.cn/v1`，模型 `agnes-3.0-flash`
- 需要实名

### 4. 智谱 BigModel — 永久免费

- 额度：`glm-4.7-flash` 永久免费（200K 上下文），并发 1、限流重，适合后台批处理
- 入口：https://open.bigmodel.cn
- 接入：BaseURL `https://open.bigmodel.cn/api/paas/v4`，模型 `glm-4.7-flash`

### 5. AMD Radeon Token Factory — 每日 $5

- 额度：每日 $5 成本上限 + 60 RPM（北京时间零点重置）；完善资料得 100 积分，用 1 分兑换解锁建 Key
- 入口：https://developer.amd.com.cn/radeon/tokenfactory
- 接入：BaseURL `https://developer.amd.com.cn/radeon/api/v1`，模型 `DeepSeek-V4-Flash`

### 6. 魔搭 ModelScope — 每日 250 魔粒（2026-12-19 实测账号就绪）

- 额度：每日登录送 200 魔粒，绑定阿里云账号再 +50，当日有效、不用清零；主流模型 1 魔粒/次，约等于每天 250 次调用
- 门槛：魔搭账号须绑定一个已实名的阿里云账号，邮箱须验证
- 入口：https://modelscope.cn ，令牌在 https://modelscope.cn/my/settings/token 建（选细粒度令牌，只给调用推理 API 的权限）
- 接入：BaseURL `https://api-inference.modelscope.cn/v1`，令牌当 API Key 用
- 小提醒：魔粒靠每日登录发放，可以让你的 AI 助手每天自动登录领一次

### 7. 阿里云百炼 — 新人 7000 万+（2026-12-19 核实规则）

- 额度：首次开通自动发放 70+ 模型各 100 万免费 tokens，合计 7000 万+，有效期 90 天（从开通日起算）
- 门槛：阿里云账号须实名；只在华北2（北京）地域生效，控制台先切地域
- 入口：https://bailian.console.aliyun.com ，开通后到 API Key 页建 `sk-` 开头的 Key
- 接入：BaseURL `https://dashscope.aliyuncs.com/compatible-mode/v1`
- ⚠️ 重要：开通后立刻打开「免费额度用完即停」开关（默认关）——不开的话，免费额度用完会自动转按量扣费

### 排队候选（还没实测，想试自己领）

- 百度千帆：已开通、免费额度已到账（当前有额度模型以控制台为准，约 3 个月有效），实测中；注意它没有「用完即停」开关，后付费保持关闭、盯着用量
- NVIDIA NIM、Nebius（$25 / 90 天）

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

- **高峰链 auto:peak**（后台批处理，先烧快到期的）：七牛 → 魔搭 → AMD → Agnes → 智谱 → TokenHub → 百炼
- **交互链 auto:interactive**（日常对话，稳字当头）：魔搭 → Agnes → AMD → TokenHub → 百炼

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

## 进阶资源

- https://github.com/nejib1/Free-LLM — 国外免费 provider 目录
- https://github.com/pacocartones/free-llm-api-hub — 持续核验的免费额度数据集
- https://github.com/guihuashaoxiang/FreeLLM-API-KeyHub — 国内免费额度与活动汇总
