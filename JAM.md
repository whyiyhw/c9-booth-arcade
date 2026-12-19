# JAM.md — 参赛一页纸

> 按 `minigame-craft/references/ship.md` 的 `[硬]` 条目建立。**未填的项标「待站主确认」，不编。**

## 赛事

> **以下全部来自官方 Rules 页原文**（2026-12-17 经 Wayback 快照取到，规则页本身被 Cloudflare 拦）。
> 取件时间戳：`web.archive.org/web/20261216101344/https://cloud9.devpost.com/rules`

| 项 | 内容 |
|---|---|
| 赛事全名 | **Cloud9 x JetBrains: Sky's The Limit Hackathon 2026**（副标题「Scout smarter. Draft sharper. Build with JetBrains.」） |
| 赛事链接 | **https://cloud9.devpost.com/** |
| Rules 页 | https://cloud9.devpost.com/rules |
| 提交入口 | https://cloud9.devpost.com/challenges/start_a_submission |
| 项目画廊 | https://cloud9.devpost.com/project-gallery |
| 主理方 | Sponsor: Cloud9 Esports, Inc.（Santa Monica, CA）<br>Administrator: Devpost, Inc. |
| 截止 | **2027-01-12 11:00 AM PST**<br>= `2027-01-12T19:00:00Z` = 北京时间 **2027-01-13 03:00** |
| 距截止 | 约 **25 天**（按 2026-12-17 PST 计） |
| 截止后能否更新 | **不能。** 原文：「Once the Submission Period has ended, you may not make any changes or alterations to your Submission」——只能继续更新你自己 Devpost 作品集，但提交内容冻结 |
| 评审期 | 2027-01-27 3:00 PM PST – 2027-02-03 3:00 PM PST |
| 公布 | 约 2027-02-08 12:00 PM PST |
| 团队 | 个人 / 团队 / 组织均可；组队须指定一名 Representative |
| 删除的地区限制 | 巴西、魁北克、俄罗斯、克里米亚、古巴、伊朗、朝鲜等美国法律禁止地区。**中国大陆不在排除名单内** |
| 奖池 | $25,000，7 个现金奖 |
| 目标奖项 | **Best of Category 3**：$6,000 + $100 Cloud9 商品卡 + JetBrains All Products Pack 一年 + GDC 门票 + GDC 全程差旅 + GRID Premium 一年<br>**Runner-up Category 3**：$2,000 + $100 商品卡 + All Products Pack 一年<br>**Bonus（Best AI-Powered Workflow Story）**：$1,000 + $100 商品卡 + All Products Pack 一年<br>一个项目最多拿 1 个品类奖 + 1 个附加奖 |

## 官方评审 5 条（等权重，原文翻译）

1. **Technological Implementation**：项目**多彻底、多熟练地使用了 JetBrains 工具**？是否体现了真实投入与非平凡的实现？
2. **Design**：是否交付完整连贯的产品体验，而不只是一个技术 demo？
3. **Potential Impact**：是否可信地解决了一个真实受众的真实问题，且演示确实解决了它？
4. **Quality of the Idea**：概念多有创意/多新，与现有概念差异多大？
5. **Presentation**：视频是否清楚展示了端到端可用？是否讲清了解决什么问题、给谁、为什么重要？

## 官方对 Category 3 的原文要求

> **Category 3 (Event Mini Game):** Use a JetBrains tool (**Rider recommended**) to build a mini game playable at a Cloud9 booth or event. Any data may be used; games may optionally use the same GRID data available to Categories 1 and 2.

## 提交必须含（缺一项即不合规）

| # | 要求 | 原文关键句 |
|---|---|---|
| 1 | **用至少一个 JetBrains 工具构建** | IDE（IntelliJ/PyCharm/WebStorm/**Rider**/DataGrip）、JetBrains Air、或 AI Coding Agent **Junie** |
| 2 | **公开代码仓库** | GitHub / GitLab / Bitbucket，含全部源码+资产+运行说明；**鼓励提交 `.idea` / `.junie` / `.air` 目录作为佐证** |
| 3 | **仓库必须 public + 开源** | 「must be public and open source by including an open source license file. This license should be **detectable and visible at the top of the repository page (in the About section)**」 |
| 4 | **文字描述** | 说明功能，并**演示使用了指定技术**（至少一个 JetBrains 工具） |
| 5 | **可评审的 demo 链接** | 网站给在线 demo；否则给评委能跑起来的构建（仓库+安装说明 / itch.io / 下载链接） |
| 6 | **演示视频 ≤ 3 分钟** | 必须在 **YouTube 公开可见**，链接填在提交表；须包含**在目标设备上运行的实拍**；不得含第三方商标或未授权音乐 |
| 7 | **Methodology Write-up** | 简短说明方法与工具如何解决该品类的问题 |
| 8 | **全英文** | 所有材料须英文，否则需提供英文翻译 |
| 9 | Bonus 用 | 一篇公开文档 / 博客（Dev.to、Medium 等）/ 社交长帖 / 短视频 / 仓库里的 `AI_SHOWCASE.md`，讲用 JetBrains IDE、Junie 或 Air 的经历 |

## 概念

**你通过 `拍死正在啃机械键盘的 Bug` 达成 `守住键盘 30 秒`，同时受 `每拍死一只就分裂成两只更小的` 约束。**

一句话梗：**修一个 Bug，长出两个。**

## 当前交付物

| 项 | 路径 / 地址 |
|---|---|
| 主线版本 | `prototypes/bugbash-v6/index.html`（单文件 23.5 KB，自包含） |
| **公开仓库** | https://github.com/whyiyhw/c9-booth-arcade（public，MIT） |
| **公网 demo** | https://whyiyhw.github.io/c9-booth-arcade/ （GitHub Pages） |
| 直接玩 | https://whyiyhw.github.io/c9-booth-arcade/prototypes/bugbash-v6/index.html |
| 原型对比页 | https://whyiyhw.github.io/c9-booth-arcade/prototypes/ |
| JetBrains 证据 | `.idea/`（WebStorm 项目配置）+ `docs/ide/`（四份 WebStorm 离线 inspection 输出：12-17 reduced profile 与 12-18 default profile 两次运行，各出整仓 + 本构建单文件；两次 `[ERROR]` 数 0 vs 101 的原因与复现命令见 README § Build with JetBrains） |
| 版本演进 | V1 存档 / V2 结算彩蛋 / V3 苍蝇拍 / V5 特殊虫+掉落 / **V6 三档难度（主线）** |
| 实验记录 | `EXPERIMENTS.md`（实验 #1–#8） |
| 盲测记录表 | `docs/BLINDTEST-BUG-BASH.md` |

## 最小可玩（已达成）

- **核心动作**：拍（鼠标=苍蝇拍，手指=直接点）
- **钩子**：拍死一只 → 裂成两只 → 越修越多
- **开始**：待机画面直接拍虫 = NORMAL 开局；或点难度键选档开局
- **玩**：30 秒，第 19 秒键帽掀开虫群涌出
- **结束**：`PATCHED!` / `INFESTED!` + `x FIXED / y SPAWNED`
- **重来**：结算 5 秒后自动回待机，再碰即开新局

## 评判标准（站主最新口径，覆盖 AGENTS.md 的旧四条）

1. **一眼惊艳**：待机静帧能当海报
2. **机制有梗**：一句话能复述
3. **零学习成本**：第一下触碰就懂，不许靠读字
4. **30 秒内有一个想截图的瞬间**
5. 展台语境：路人、碎片时间、手机为主、旁边有人排队

> 旧的四条硬线（前 5 秒零停顿 / 贪与赌的戏剧性 / 最后 15 秒失控 / 结束 1 秒想重开）**已被站主退役**，仅留档在 `EXPERIMENTS.md` 实验 #5。

## 待做（按砍的顺序，越靠前越先砍）

**合规项（不做就交不上去，不是优化）**

1. ~~**公开仓库 + 开源协议文件**~~ → 已做：https://github.com/whyiyhw/c9-booth-arcade，MIT，About 区可见。
2. ~~**JetBrains 工具的实际使用证据**~~ → 已做：装 WebStorm 2026.3，在 IDE 里打开本仓生成 `.idea/`（已提交），并用 WebStorm 自己的 `inspect.sh` 跑了两次离线检查（reduced profile 与 default profile），四份输出全部进了 `docs/ide/`。两个 profile 的 `[ERROR]` 数不一致（0 vs 101），已在 README 与 `AI_SHOWCASE.md` § 5 写明是哪些 inspection 被关掉造成的，以及怎么复现。注意：这抬的是「有没有用」，不是「用得多深」——深度靠 `AI_SHOWCASE.md`。
3. **英文材料** —— 描述、视频、测试说明都要英文。

**交付项**

4. **YouTube 演示视频 ≤ 3 分钟**（含实拍、英文、无第三方音乐）
5. **文字描述（讲功能 + 讲怎么用了 JetBrains 工具）**
6. **Methodology Write-up**
7. ~~**评委可跑的 demo 链接**~~ → 已做：GitHub Pages `https://whyiyhw.github.io/c9-booth-arcade/`

**优化项（合规了以后再说）**

8. ~~难度选择~~ → V6 已做
9. **`prefers-reduced-motion`**（当前不响应，动画照跑）
10. **音效**（当前零音频。注意：展台嘈杂，且视频里加音效要考虑版权）

## 砍单记录

| 时间 | 砍了什么 | 为什么 |
|---|---|---|
| 2026-12-17 | 60 秒一局 → 30 秒 | 站主原话「60 秒容易无聊」 |
| 2026-12-17 | 七个方向（音游/弹球/单键/超频/擦弹/工单/连锁烟花） | 站主全部否决，详见 EXPERIMENTS.md 实验 #1–#7 |
| 2026-12-17 | TAB WARS 拔河 | 站主评为「我不知道要按什么」，转保底 |

## 已知缺口（本节由 seek 审计，未经站主确认）

见 `docs/COMPETITION-GAPS.md`。
