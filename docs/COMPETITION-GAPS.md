# 参赛交付缺口审计 · 第二版

> 这一版把「未知」全部换成了**官方原文**。数据来源：`https://cloud9.devpost.com/rules`
> 规则页本身被 Cloudflare 拦（curl/浏览器都 403），我取的是 Wayback 快照 `20261216101344`
> 加上 Devpost 公开 API `devpost.com/api/hackathons?search=jetbrains`（返回 id 31571）。

## 〇、先把赛事本身钉死

| 项 | 官方事实 |
|---|---|
| 全名 | **Cloud9 x JetBrains: Sky's The Limit Hackathon 2026** |
| 链接 | https://cloud9.devpost.com/ |
| 提交入口 | https://cloud9.devpost.com/challenges/start_a_submission |
| 截止 | **2027-01-12 11:00 AM PST** = `2027-01-12T19:00:00Z` = **北京时间 2027-01-13 03:00** |
| 距今 | 约 **25 天** |
| 截止后能否改 | **不能。** 原文：「Once the Submission Period has ended, you may not make any changes or alterations to your Submission」 |
| 评审 | 2027-01-27 3PM PST – 2027-02-03 3PM PST |
| 公布 | 约 2027-02-08 |
| 报名人数 | 3976（Devpost API）；规则页侧栏显示 Participants 2507 |
| 奖池 | $25,000 / 7 个现金奖 |
| 地区限制 | 排除巴西、魁北克、俄罗斯、克里米亚、古巴、伊朗、朝鲜等。**中国大陆不在排除名单** |

**「截止后不能改」这条回答了上一版我列的最大的未知。** 它直接决定排期：**1 月 12 日 PST 11:00 之后，提交内容一个字都不能动。** 所以打磨必须在那之前收尾，最后几天只能做验证不能做改动。

## 一、🔴 最严重的一条：官方要求「用 JetBrains 工具构建」，而本仓没有

这是**合规门槛，不是加分项**。官方原文，Category 3：

> Use a JetBrains tool (Rider recommended) to build a mini game playable at a Cloud9 booth or event.

提交要求第 1 条：

> Include a Project built with the required developer tools...

描述要求：

> Include a text description ... and demonstrates use of the required technology: at least one JetBrains tool, such as a JetBrains IDE (for example IntelliJ IDEA, PyCharm, WebStorm, Rider or DataGrip), JetBrains Air ... or AI Coding Agent Junie.

而本仓的实际情况（**2026-12-18 复核，已与下文一、二两节的旧结论不同**）：

| 检查项 | 结果 |
|---|---|
| `.idea/` 目录 | **已提交**（`.gitignore` / `.iml` / `modules.xml` / `vcs.xml` 共 4 个文件，`git ls-files .idea`） |
| `docs/ide/` inspection 输出 | **已提交**四份：两次运行（12-17 reduced profile / 12-18 default profile）各出整仓 + 本构建单文件。**两次的 `[ERROR]` 数不一致（0 vs 101），已在 README 与 `AI_SHOWCASE.md` § 5 里写明原因和复现命令** |
| 本机 JetBrains IDE | **`/Applications/WebStorm.app` 2026.3.2**，另有 DataGrip |
| `.run/` 目录 | 不存在（未做运行配置） |
| `.junie/` 目录 | **已删除（2026-12-18）**。它此前是空目录，而空目录 git 根本不会提交——仓库里等于从不存在。留着只会像一个「想过但没做」的痕迹，按站主决定删掉 |
| `junie` CLI | 未安装。JetBrains 官方 `4327.4` 包在本机验证可运行（`--version` → `26.12.2`），但认证需站主在浏览器登 JetBrains 账号，agent 走不到那一步 |

**所以第 1 条不再是 0 分。** 官方要求「至少一个 JetBrains 工具」，WebStorm + 已提交的 `.idea/` + 四份 inspection 输出已经满足这一条。`.junie/` / `.air/` 是官方**鼓励**（encouraged），不是 required：

> we encourage committing your .idea, .junie or .air folder as supporting evidence.

`.idea/` 已经在仓库里，这一项的证据是实的。**仍未抬起来的是「深度」**：两次盲评都判 Technological 2/5，理由一致——七秒 `Inspect Code` 只证明「文件在 WebStorm 里打开过」，不证明「在里面构建过」。真正的抬分项是 `AI_SHOWCASE.md`（第七节第 9 条），那是仓库任务，不是视频任务。

## 二、🔴 第二条：没有公开仓库、没有开源协议

官方要求：

> Provide a URL to your code repository for judging and testing on either GitHub, GitLab or Bitbucket. The repository must contain all source code, assets, and instructions needed for the project to run.
>
> The repository must be **public and open source by including an open source license file. This license should be detectable and visible at the top of the repository page (in the About section)**.

本仓实际情况（**2026-12-18 复核**）：

```
$ git -C ~/code/github/whyiyhw/c9-booth-arcade remote -v
origin  https://github.com/whyiyhw/c9-booth-arcade.git (fetch)
origin  https://github.com/whyiyhw/c9-booth-arcade.git (push)
$ ls LICENSE README.md
LICENSE     README.md
```

**这一条已经补齐**：remote 指向公开 GitHub 仓，`LICENSE` 是 MIT，`README.md` 有 Play it / How it plays / Controls / Build with JetBrains / Verification / Repository layout 六节。下文是本审计写下时的原始状态，保留作为它当时确实是 0 的记录。

这条和第一条是连着的：要证明「用 JetBrains 构建」，最自然的证据就是那个公开仓库里的 `.idea/` 目录——那个目录现在已经在里面了。

## 三、🔴 第三条：demo 链接评访问不到

官方要求：

> Provide a link to a working demo if your project is a website. ... The Entrant must make the Project available free of charge and without any restriction, for testing, evaluation and use by the Sponsor, Administrator and Judges until the Judging Period ends.

当前 demo 是 `http://<booth-host>:8175/prototypes/bugbash-v6/`——**Tailscale 内网地址**。评委在 Cloud9 / Devpost 那边访问不到。

需要：一个公网可访问的静态托管（GitHub Pages / Netlify / Vercel / Cloudflare Pages 皆可，单文件游戏拖上去就行）。

## 四、官方的 5 条评审标准（和站主那 5 条不是一回事）

**等权重 5 条：**

1. **Technological Implementation** —— 多彻底、多熟练地用了 JetBrains 工具？是否体现真实投入、非平凡实现？
2. **Design** —— 完整连贯的产品体验，不只是技术 demo
3. **Potential Impact** —— 可信地解决真实受众的真实问题，且演示确实解决了
4. **Quality of the Idea** —— 多有创意/多新，与现有概念的差异
5. **Presentation** —— 视频是否展示端到端可用？是否讲清解决什么问题、给谁、为什么重要？

**这是我要指出的一个结构性偏差**：

站主最近几轮把评判标准换成了「一眼惊艳 / 机制有梗 / 零学习成本 / 30 秒想截图 / 展台围观」。这套标准**只覆盖了官方第 2 条（Design）的一部分**，外加一点第 4 条（Quality of the Idea）。

官方第 1 条（JetBrains 使用）、第 3 条（Potential Impact 的真实问题）、第 5 条（Presentation 视频）——**这三条当前没有任何投入**。

> **2026-12-18 复核后这句已过时。** 第 1 条有投入了（WebStorm + `.idea/` + 四份 inspection + `AI_SHOWCASE.md`），第 5 条有一支 35 秒成片（未上传 YouTube），第 3 条仍然没有真实受众证据——没有真人盲测记录，没有展台实拍。所以现在是 **1 条有证据、1 条有片子没上线、1 条还是空的**，不是三条全零。

我可以明确说：**按现在这个状态提交，拿到 Category 3 冠军的概率极低**，不是因为游戏不好，是因为 5 条里有 3 条是 0 分。$6,000 那条奖看的是 5 条，不是单条。

> 上面这句判断写于三条全零的时候。今天能说的是：Technological 两次盲评都是 2/5，Presentation 三次盲评分别是 13 / 15 / 15（满分 25，评的是片子与脚本），Impact 一次都没有测过。**我不给总分**——5 条等权怎么加权是评审的事，agent 算一个总分只是把自己的假设写成事实。能确认的是：三条里两条已经从 0 变成有材料，Impact 仍是空的，它要真人在展台前站 5 秒，agent 拍不出来。

## 五、Category 3 的具体要求（原文）

> Use a JetBrains tool (**Rider recommended**) to build a mini game playable at a Cloud9 booth or event. Any data may be used; games may optionally use the same GRID data available to Categories 1 and 2.

- **Rider 是他们推荐的**（Rider 是 JetBrains 的 .NET/游戏开发 IDE）。推荐不等于强制，任何 JetBrains 工具都行。
- 原文说「a mini game playable at a Cloud9 booth or event」——**BUG BASH 完全对得上这个场景**（30 秒、路人上手、手机/展台机）。这一点本仓是做对了的。

## 六、提交材料清单（逐条对照本仓现状）

| # | 官方要求 | 本仓现状（**2026-12-18 复核**） |
|---|---|---|
| 1 | 用至少一个 JetBrains 工具构建 | ✅ **满足** — WebStorm 2026.3.2 + 已提交的 `.idea/` + `docs/ide/` 四份 inspection 输出（两次运行，见第一节的 profile 差异说明） |
| 2 | 公开代码仓库（GitHub/GitLab/Bitbucket），含全部源码+资产+运行说明 | ✅ **满足** — `github.com/whyiyhw/c9-booth-arcade`，README 六节：Play it（含 Pages 链接+单文件）/ How it plays / Controls / Build with JetBrains / Verification / Repository layout |
| 3 | 仓库 public + 开源 LICENSE 在 About 区可见 | ✅ **满足** — MIT，`LICENSE` 在仓根 |
| 4 | 文字描述（讲功能 + **演示用了 JetBrains 工具**） | ⚠️ Description 仍未写；README § Build with JetBrains 已有可搬的素材 |
| 5 | 可评审的 demo 链接 | ✅ **满足** — GitHub Pages 已部署（见 README 顶部链接） |
| 6 | 演示视频 ≤ 3 分钟，**YouTube 公开**，含**目标设备实拍**，无第三方商标/音乐 | ⚠️ `video/bugbash-demo-v4.mp4` 35 s 已成片（本地，未传 YouTube）；**缺目标设备实拍** |
| 7 | Methodology Write-up | ❌ 未写。素材在 `EXPERIMENTS.md`（八轮假设+实测）、`HANDOFF-ASTRA.md`、`AI_SHOWCASE.md`（分工与合作方法） |
| 8 | 全英文（否则需附英文翻译） | ⚠️ README 是英文；`docs/` 与 `JAM.md` 仍是中文 |
| 9 | Bonus：公开文档 / 博客 / 短视频 / `AI_SHOWCASE.md` | ⚠️ **`AI_SHOWCASE.md` 已成文**（7 节，含「哪个数字复现不了」那一节）。它是唯一能抬 Technological 2/5 的项，**抬没抬起来要评审说，不是我们说** |

## 六之二、2026-12-18 这次复核推翻了什么

三处，都是「之前写着已做 / 做不到，现在不一样了」：

| 项 | 旧记录 | 实际 |
|---|---|---|
| 「本机没有 JetBrains IDE」 | 第一节与第八节第 1 条都这么写 | `/Applications/WebStorm.app` 2026.3.2 已装，`.idea/` 已提交 |
| 「没有公开仓库 / 没有 LICENSE」 | 第二节 | remote 指向公开仓，MIT，Pages 返回 200 |
| 「inspection 输出两份，`[ERROR]` 为 0」 | 第一节 | **四份**，两次运行。默认 profile 那次是 101 个 `[ERROR]`，全是 `CssUnresolvedCustomProperty` 误报。原因与复现命令在 README § Build with JetBrains 与 `AI_SHOWCASE.md` § 5 |

**第二节到第九节里那些「本机没有 / 从来没推过」的原文没有删** —— 它们是这份审计在当时为真的记录，删掉就变成「一直是这个样子」，那是另一种不诚实。新增的复核段落才是当前状态。

## 七、按截止日倒排的建议顺序

**注意：这是排期建议，不是设计建议。设计仍是 Astra 的判断权。**

| 时间窗 | 动作 | 理由 |
|---|---|---|
| 12/17 – 12/20 | **装 JetBrains IDE（Rider 或 WebStorm）→ 在 IDE 里打开这个仓 → 提交 `.idea/` 目录** | 这是唯一一条能把 0 分变有分的动作，越早做越好。而且它同时解决 1、2 两条的证据问题 |
| 12/17 – 12/20 | **建 GitHub 公开仓 + MIT LICENSE + README** | 官方硬要求；About 区要能看到 license |
| 12/21 – 12/31 | **公网部署 demo**（GitHub Pages 最省事） | 评委要能访问 |
| 12/21 – 1/02 | **真人盲测**（至少 3 人，表已备） | 支撑第 2、3 条评审 |
| 1/02 – 1/08 | **写英文描述 + Methodology + `AI_SHOWCASE.md`** | 第 4、7 条 + 附加奖 |
| 1/05 – 1/10 | **拍演示视频（≤3 分钟，YouTube）** | 第 6 条 + Presentation，1/5 权重 |
| **1/10 之后** | **只验证，不改功能** | 因为 1/12 11:00 PST 之后一个字都不能动 |
| 1/12 前留 24h | 提交 + 复核 | 卡点不留到最后一小时 |

## 八、我做不到的（需要站主或 Astra）

1. **装 JetBrains IDE**：本机没有。要么站主装，要么换一台有 IDE 的机器。
2. **建公开 GitHub 仓**：要推代码、要选协议、要考虑是否公开。这是站主的事（本仓历史上有「不推 GitHub」的约定，但那条约定和参赛规则直接冲突了）。
3. **真人盲测**：要现场递手机。
4. **拍视频 / 录 YouTube**：我录像质量为 0，且没有陈述能力。
5. **英文文案**：能写，但需要站主审口吻。

## 九、一处需要站主现在就拍板的冲突（**已解决**）

`AGENTS.md` / 交接文档里写着「本目录是只在本机的 git 仓库，不推 GitHub」（这条来自 idea_finder 的规矩）。但黑客松规则**硬性要求公开仓库**。

**这条冲突已经消解**：仓库已推公开 GitHub（`github.com/whyiyhw/c9-booth-arcade`），MIT 协议，Pages 已上线并验证可访问（`https://whyiyhw.github.io/c9-booth-arcade/` 返回 200，`/prototypes/bugbash-v6/` 也返回 200）。那条「不推 GitHub」的规矩属于 idea_finder，不适用于本仓。
