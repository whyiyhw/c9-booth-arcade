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

而本仓的实际情况：

| 检查项 | 结果 |
|---|---|
| `.junie/` 目录 | **存在但是空的**（`ls -la` 只有 `.` 和 `..`） |
| `.run/` 目录 | 不存在 |
| `.idea/` 目录 | 不存在 |
| 本机 JetBrains IDE | **`/Applications` 里没有任何 JetBrains 产品** |
| `junie` CLI | 本机没有 |
| 任何 JetBrains 工具的使用痕迹 | **零** |

**这条直接打到官方评审 5 条里的第 1 条（Technological Implementation：「项目多彻底、多熟练地使用了 JetBrains 工具？」）—— 这一条占 1/5 权重，当前得分等于 0。**

而且官方**鼓励**提交 `.idea` / `.junie` / `.air` 目录作为佐证：

> we encourage committing your .idea, .junie or .air folder as supporting evidence.

这三个目录当前一个都没有。

## 二、🔴 第二条：没有公开仓库、没有开源协议

官方要求：

> Provide a URL to your code repository for judging and testing on either GitHub, GitLab or Bitbucket. The repository must contain all source code, assets, and instructions needed for the project to run.
>
> The repository must be **public and open source by including an open source license file. This license should be detectable and visible at the top of the repository page (in the About section)**.

本仓实际情况：

```
$ git -C ~/code/github/whyiyhw/c9-booth-arcade remote -v
（空）
$ ls LICENSE* README*
（都没有）
```

**本仓没有任何 remote**——从来没推过任何地方。也没有 LICENSE，也没有 README。

这条和第一条是连着的：要证明「用 JetBrains 构建」，最自然的证据就是那个公开仓库里的 `.idea/` 目录。仓库不存在，证据就无处可放。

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

我可以明确说：**按现在这个状态提交，拿到 Category 3 冠军的概率极低**，不是因为游戏不好，是因为 5 条里有 3 条是 0 分。$6,000 那条奖看的是 5 条，不是单条。

## 五、Category 3 的具体要求（原文）

> Use a JetBrains tool (**Rider recommended**) to build a mini game playable at a Cloud9 booth or event. Any data may be used; games may optionally use the same GRID data available to Categories 1 and 2.

- **Rider 是他们推荐的**（Rider 是 JetBrains 的 .NET/游戏开发 IDE）。推荐不等于强制，任何 JetBrains 工具都行。
- 原文说「a mini game playable at a Cloud9 booth or event」——**BUG BASH 完全对得上这个场景**（30 秒、路人上手、手机/展台机）。这一点本仓是做对了的。

## 六、提交材料清单（逐条对照本仓现状）

| # | 官方要求 | 本仓现状 |
|---|---|---|
| 1 | 用至少一个 JetBrains 工具构建 | ❌ 零 |
| 2 | 公开代码仓库（GitHub/GitLab/Bitbucket），含全部源码+资产+运行说明 | ❌ 无 remote，无 README |
| 3 | 仓库 public + 开源 LICENSE 在 About 区可见 | ❌ 无 LICENSE |
| 4 | 文字描述（讲功能 + **演示用了 JetBrains 工具**） | ❌ 未写 |
| 5 | 可评审的 demo 链接 | ⚠️ 有，但只有内网 |
| 6 | 演示视频 ≤ 3 分钟，**YouTube 公开**，含**目标设备实拍**，无第三方商标/音乐 | ❌ 无 |
| 7 | Methodology Write-up | ❌ 无 |
| 8 | 全英文（否则需附英文翻译） | ❌ 全仓中文 |
| 9 | Bonus：公开文档 / 博客 / 短视频 / `AI_SHOWCASE.md` | ⚠️ 素材极其充足（8 轮实验 + 跨机 agent 协作），但没有成文 |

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

## 九、一处需要站主现在就拍板的冲突

`AGENTS.md` / 交接文档里写着「本目录是只在本机的 git 仓库，不推 GitHub」（这条来自 idea_finder 的规矩）。但黑客松规则**硬性要求公开仓库**。

**这两条互斥。** 不是我能决定的，需要站主明确一句：这个仓要不要推公开 GitHub。
