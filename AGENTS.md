# AGENTS.md — c9-booth-arcade

> Cloud9 × JetBrains 黑客松 · **Category 3（Event Mini-Game，线下展台）** 的原型仓库。
> 本文件规定两件事：**视觉素材怎么出**（`gflow`）、**交付前怎么盲审**（`web-gemini`）。其余照既有工作流。

## 定位

做一个能摆在电竞展台机台上、路人 3 秒看懂、60 秒一局、围观有戏的浏览器小游戏。

- **目标奖项**：主赛道 Category 3（冠军 $6,000 / 亚军 $2,000）+ 附加奖 Best AI-Powered Workflow Story（$1,000，用 JetBrains + AI Agent 做游戏的工程复盘）。
- **截止**：2027-01-12。
- **判定标准（四条硬线）**：前 5 秒零停顿；中间有「贪与赌」的戏剧性；最后 15 秒指数级失控；结束 1 秒内想重开。
- **方法论**：全程按 skill `minigame-craft`（当前 v0.7.1）的阶段 A 纪律走——先证明「值得重复」，再扩张体量。

## 仓库结构

```
prototypes/index.html     三原型并列对比页（真机截图 + 试玩入口 + ?dur=15 短局）
prototypes/overclock/     《OVERCLOCK DIVE》超频深潜（CRT 示波器）
prototypes/graze/         《GRAZE COMPILER》擦弹诱杀（瑞士丝网印刷）
prototypes/rig09/         《RIG-09 : LIVE DEPLOY》工业控制面板
prototypes/shots/         对比页用的实机截图（Playwright 自动生成，勿手改）
index.html                实验 #4 弹球版（已被判定品类不合适，仅留档）
EXPERIMENTS.md            每一次实验的 5 行假设 + 实测数据（**每轮必写**）
```

---

## 一、视觉素材生产：`gflow`（Google Flow 生图 / 生视频）

`gflow` 在本机是**已登录可用**的生图 CLI，同时被注册成 agy 的 MCP server。

### 现状（用时先核对，别凭记忆）

```bash
gflow --version                 # 0.119.0
gflow auth list                 # 确认默认 profile 的 Session = present（不抄账号进规则）
gflow credits list              # 当前余额（只读，不消耗额度）
gflow models                    # 可用模型与别名
```

- **MCP 接法**：`~/.gemini/config/mcp_config.json` 里 `gflow` → `gflow mcp run`（stdio）。agy 会话可直接调它的生图能力。
- **产物落点**：CLI 默认落 `~/Downloads/gflow-cli/`（含 `images/<YYYY-MM-DD>/`）；**本仓库的最终选图必须用 `--out prototypes/art/` 显式归位**，留在默认目录的不算交付。
- **出口通道**：Google 系域名走专属通道 `127.0.0.1:7896`（`com.whyiyhw.antigravity-jp`）。作为 agy 的 MCP server 运行时自动继承；独立调用若报 `User location is not supported` / `FAILED_PRECONDITION`，是通道故障，**立即停手报给用户，零重试、不改代理变量**（重试必然继续失败；细则见 `~/butler-home/AGENTS.md`）。

### 什么时候用

| 场景 | 命令 |
|---|---|
| 定方向前的概念图（本仓库已用过） | `gflow image generate "<prompt>" --aspect 16:9 --model nano2 -n 2` |
| 正式 Key Art / 展台大屏背景 | `gflow image t2i "<prompt>" --aspect 16:9 -n 3 --out prototypes/art/` |
| 以已选中的风格图为参考再派生 | `gflow image i2i "<prompt>" --ref <风格图路径> --aspect 16:9` |
| 拆图层（背景 + 透明 RGBA，便于网页合成） | `gflow image layers <mediaId>` |
| 出矢量（标题字 / 几何图形可直接进 SVG） | `gflow image svg "<prompt>"` |
| 展台循环动效 / 参赛视频 | `gflow video t2v` / `i2v` / `r2v`（**最贵，先算账**） |

### 出图规格（本仓库约定）

- **画幅**：展台大屏与对比页统一 `16:9`；手机分享图才用 `9:16`。
- **模型**：概念探索用默认 `nano2`（Nano Banana 2.1）；要正式交付的 Key Art 用 `nano-pro` 或 `nano3`。
- **张数**：一次 `-n 2~4` 出变体，**先挑一张再放大**，不要一上来就追 4K。
- **风格必须对齐原型**：三个原型的视觉底座分别是 CRT 示波器（磷光绿/告警红）、瑞士丝网印刷（米白/藏青/正红 + 半调网点）、工业面板（拉丝铝/LCD/橙色闸刀）。出图 prompt 要把主色与材质写死，**不要出成通用赛博霓虹**。

### 红线

1. **先看余额再花钱**：任何生成类命令前先 `gflow credits list`（只读不扣费）。
2. **计费以 CLI 自述为准，不背清单**：跑之前用 `gflow --help --json | jq` 核该子命令的 `spends_credits`（**`gflow capabilities` 里没有这个字段**；版本升级后清单会漂：`image upscale` 不花钱、`video upscale` 花钱，别看名字猜）。
3. **批量前设额度护栏**：`GFLOW_CLI_MAX_CREDITS`（超了以 **exit 45** 拒绝，不扣费）。本仓库口径：`-n >2`（**包括全局推荐的 `-n 3~4`**）、`image batch`、`run`、`movie run`、循环调用，一律算批量。默认硬顶：概念变体 **≤ 50 credits**，Key Art 单次 **≤ 120 credits**，动效/视频先报预算。一轮实验的总消耗要能说出口。
4. **浏览器可见性**：默认 `--browser-visibility auto`（先 headless，被拒才开窗口一次）。需要人肉确认时显式 `--headed`，**不要靠反复重试**。
5. **生成物进 `prototypes/art/`**，不进 `prototypes/shots/`（后者是自动化截图目录，会被脚本覆盖）。
6. **生成图不进 git 大文件库**——单张 <2 MB 的最终选图可以提交；候选与中间产物留在 `~/Downloads/gflow-cli/`。

---

## 二、交付盲审：`web-gemini`（网页版 Gemini 外审通道）

细则全书在 skill `web-gemini`（`~/.agents/skills/web-gemini/SKILL.md`，版本以 `__wg.version` 为准，别抄死数）。这里只放**本仓库必须遵守的部分**。

### 本仓库的触发点（这是硬门禁，不是建议）

必须送一轮盲审的两类时刻：

1. **评审提交前**：参赛描述文案、视频脚本、`README`/Devpost 页面文字——属于「对外文案」。
2. **架构级改动前**：三个原型里择一深挖并重写核心循环、打包成正式交付物、与 JetBrains 工程化对接。
   > 2026-12-18：`.junie/` 已删除（它此前是空目录，git 不会提交空目录，等于证据不存在）。`.run/` 也不存在。当前 JetBrains 证据靠 **WebStorm + 已提交的 `.idea/` + `docs/ide/` 四份 inspection 输出**（12-17 reduced profile / 12-18 default profile 两次运行，`[ERROR]` 数 0 vs 101 的差异和复现命令写在 README 与 `AI_SHOWCASE.md` § 5），已满足官方「至少一个 JetBrains 工具」的门槛。想要更深的证据得真跑 Junie（需要站主在浏览器登 JetBrains 账号，Lite 档免费）。

可以豁免、但**必须在交付说明里写 `[未外审]`**：阶段 A 灰盒迭代、本地 WIP 草稿、纯参数调优、Playwright 自测脚本本身。

### 通道怎么走

```bash
node ~/.agents/skills/web-gemini/scripts/cdp-bridge.js      # 单例桥，常驻
curl -s http://127.0.0.1:18799/health                       # {"ready":true,...}
```

- 桥**只起一次**：Chrome 144+ 的 remote-debugging 授权按连接计，每起一个新 MCP 进程用户就要点一次 Allow。**`ready:true` 不代表已连上 Chrome**——真正的 CDP 握手在第一次工具调用那一刻才发生，那时才弹 Allow（`/health` 里 `cdpConnected:false` + `inFlightRpcAgeMs` 增长 = 卡在等 Allow，不是 UUID 问题）。
- **`ready:false` / `stale:true` / `/rpc` 回 503 时，禁止 agent 自己 kill 或重起桥**，也不要反复重试连接。按 Fail-Closed 停手，把 `health` 里的 `lastError` / `hint` 原样报给用户（桥会自己判定 `stale_devtools_port` 并给出精确修复步骤）。
- 页面未登录或被人机验证拦截 → **Fail-Closed，立即停下报告**，禁止静默跳过、禁止用本地自评冒充外审。
- 模型默认优先 `Neon`（「更深入的分析 4 Neon」），`ask()` 自己会定，不要依赖「上次那个模型」。`modelFallback`（已自动降级）按风险分档：**咨询/低风险产物**照用并注明实际模型名；**高风险交付盲审**（参赛对外文案、架构级改动）若降级到轻量档，结论标 `[外审模型降级・建议人工复核]`，不算已放行。
- 提示词必须**自包含 + 开篇声明纯静态分析边界**（它看不到本仓库、终端和会话历史）。
- **收尾是流程的一部分**：按 `ask()` 返回的**精确 `chatId`** 调 `__wg.deleteChat(...)`，然后关掉自己开的页。永不删用户自己的对话。
- **拿不到 `chatId`（超时/报错/页面崩掉）时**：禁止去侧栏猜最新对话来删，只关自己开的页，并把遗留对话链接或「有遗留但无法定位」报给用户。

### 送审内容怎么脱敏

- **只喂产物**：demo 描述 + 关键参数 + 截图（`ask(prompt, { images: [...] })`，先缩到长边 ≤1600 / JPEG）+ 验收规范（`minigame-craft` 的四条硬线）。
- **不喂**：`.env`、token、内部域名、完整源码；不带自己「为什么这么做」的辩解，那是咨询（模式 A）才给的东西。
- **两轮上限**：先跑本地确定性检查（Playwright 实测 + console 零报错），再送外审；只修阻断硬伤与逻辑漏洞，**单任务最多 1 轮**（高风险 2 轮），修完不递归重审。

---

## 三、每轮必做

1. 跑完 Playwright 自测（不动脑必输 / 会玩能涨 / 60 秒闭环 / 手机端 360×740 与 390×844 / console 零报错 / 帧率）。
2. 把 5 行假设 + 实测数据写进 `EXPERIMENTS.md`（含 PASS/FAIL 与关键数字，不写"体验不错"这种话）。
3. 本地预览地址必须全 tailnet 可用：`python3 -m http.server 8175 --bind 0.0.0.0`，给用户 `http://<booth-host>:8175/prototypes/`。
4. **不擅自 `git commit`**：改完 → 用户看过 → 用户说了才提交。

## 硬约束（违反即返工）

- 原型必须**单文件自包含**：纯 HTML+CSS+JS 内联，不引 CDN / 外部字体 / 外部图片 / 外部音频。
- **禁用系统 Emoji**，图标一律内联 SVG 或 Canvas 几何绘制。
- 手机端：`scrollWidth <= clientWidth` 零横向溢出、HUD 与主操作区零遮挡、所有可点控件实测 ≥40px。
- 动画 dt 驱动（`rAF` + 时间戳差分，单帧 dt ≤ 50ms），120Hz 与 30fps 下速度一致；不用 `setInterval` 推进逻辑。
- 无 `localStorage`、无外网请求、console 零报错。
- 每个原型暴露 `window.__probe()` 供自动化读取状态。
