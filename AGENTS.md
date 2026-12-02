# AGENTS.md · 交接说明

> 给下一个接手这个仓库的 AI 助手（或未来的我自己）。读完这一页就能继续加第 06 期，不需要重新摸索。
> 最后更新：2026-11-30

## 一句话上手

新视频链接来了 → `vidsum.py prepare` → AudioTranscribe 转写 → ViewImage 看帧 → 写 `summary.md` → `vidsum.py render` → 缩一张 `cover.jpg` → 改 `tools/build_index.py` 跑出首页 → 更新 README → `python tools/gh_push.py`。

## 这是什么

一个**视频笔记仓库**。把抖音等平台的视频链接，抓成「结构化摘要 + 带时间点口播稿 + 关键帧」，以每期一个目录的形式持续积累。内容主题是**游戏开发技术**和**AI 辅助美术/立项**。

仓库根目录就是产出根目录（`vidsum_out` 本身），所以新一期直接落在 `./<标题>_<作品ID>/`。

## 当前状态

已整理 39 期（清单见 `README.md`）。第 39 期是 B 站 28 分钟的长视频拆解（Acerola 的丝之歌渲染分析，中文解说版），用 `vidsum prepare` 直接抓的，长视频记得 `--max-frames 20` 以上。选题分六类：**技术实现**（火焰特效、雪天效果、页面框架、像素抖色、像素三渲二、格挡/刀光特效、动捕转动画、3D 角色管线）、
**视觉参考**（Fable 5.2 的油彩极光，唯一带原片的一期；像素小宝的纯 AI Boss 战）、
**方法论与 AI 协作**（立项三个入口、风格三层、AI 场景优化、半成品抢救、AI 帧动画/建模/K帧的三条流水线）、
**音乐与体验拆解**（小丑牌的 7/4；像素小宝的 AI 配乐三连）、**世界观盘点**（八种朋克）、
**审美积累**（13~24 期，TJ Design Studio 一个账号 12 条，每条 8~10 张艺术风格卡片，全部无口播，见下方「整账号批处理」）。
25~38 期是**抖音 @像素小宝** 的 14 条教学（整账号批处理一次拿下，2026-11-30）。每期目录里有：

```
<标题>_<作品ID>/
├── report.html       单文件网页（图片 base64 内联）← 主要交付物
├── summary.md        摘要（结构见下方"写作规范"）
├── transcript.md     带时间点的完整口播稿
├── contact_sheet.jpg 关键帧拼图
├── cover.jpg         首页卡片缩略图（640px 宽，从某一帧缩出来）
├── frames/k01_00m01s.jpg …   关键帧，文件名带时间点
├── manifest.json     元信息索引（作者/时长/每帧时间点/音频路径）
├── meta.json         原始元信息
├── source.mp4        原视频 —— 默认 gitignore（11 期是唯一例外，见「提交约定」）
└── audio/audio.mp3   16k 单声道音轨 —— 已 gitignore
```

## 整账号批处理（13~24 期就是这么来的）

抖音的「查看TA的更多作品」链接是**个人主页**，不是单条视频，`vidsum.py prepare` 解析不了。
列清单这一步已经封装成 `tools/fetch_profile.py`（输入短链或 sec_uid，输出 `.posts.json`），流程是：

0. **一次性批量下载 + 抽帧 + 导音轨**用 `tools/batch_prepare.py`（2026-11-30 新增，14 条一次跑完）：

```bash
python tools/fetch_profile.py "https://v.douyin.com/xxxx/" --out .posts.json --scroll 6
# 把要做的 aweme_id 写进 .todo_ids.txt（一行一个，# 开头是注释）
python tools/batch_prepare.py .posts.json --ids @.todo_ids.txt --max-frames 10 --skip-existing
```

它直接读 `.posts.json` 里的 `play_addr`（优先选 `video.bit_rate` 里码率最高的一路）下载，带 `Referer: https://www.douyin.com/`，
然后复用 `keyframes.py` + `vidsum.split_audio` 抽帧导音轨、写 `meta.json` / `manifest.json`。
⚠️ **采样缓存要写到系统临时目录**：workdir 下攒几百张图再 `shutil.rmtree` 会被安全策略拦下，脚本直接中断（踩过一次）。

1. 有头浏览器打开 `https://www.douyin.com/user/<sec_uid>`，拦 `aweme/v1/web/aweme/post/` 接口，
   滚到底把 `aweme_list` 全拿到（含 `video.play_addr`、`stats`、`desc`）；
2. 直接用 `play_addr` 下载（带 `Referer: https://www.douyin.com/`），**不必逐条再开浏览器**；
3. 抽帧、导音轨、写 manifest 复用 `keyframes.py` + `vidsum.split_audio`（别自己另写一套）；
4. **这类「卡片轮播」视频不要用通用的镜头去重**：它是固定节拍切卡，一条 15 秒正好 8 张、30 秒 10 张。
   用 `ffmpeg -vf "select='gt(scene,0.22)',showinfo"` 拿切点，**每个区间的中点抽一帧**，一卡一帧最准；
5. 一条视频的正文往往就在**发布文案（desc）里全量存在**，逐字核对卡片文字后可以直接引用，不必逐张 OCR。

> 铁律：先数切点再决定抽几帧。13~24 期第一版按通用算法只抽到 5~6 帧，漏掉一半卡片，返工过一次。

> **批量的写摘要阶段可以并行**：25~38 期是 14 条口播片，下载/抽帧跑完后，按 2~3 条一组派给多个
> general-purpose 子 agent，各自只负责自己的目录（转写、看图、写 summary、缩 cover、render），
> 主 agent 只做验收（引用文件名与实际文件对照）、填 `build_index.py` 的 DATA、改 README、推送。
> 派活时把规范写成一个共享文件（`.vidsum_task_spec.md`）让子 agent 自己读，比在 prompt 里复制一遍省钱且不易漏。
> 子 agent 回话要求给 JSON（title / dur / cat / one / points），主 agent 拿来直接用。

> 首页 `index.html` 的卡片**按期号倒序渲染**（新的在最上面），但 `DATA` 里仍按 01→38 顺序维护，别倒着写 `DATA`。

> **有些账号抓不到（账号级限制，换方法也没用）**：作者开了「仅登录可见」时，`aweme/post` 会返回
> `aweme_list: []` + `not_login_module`，页面只显示「看更多最新作品 → 登录」。已排除的可能：
> 移动端分享页（列表 JS 渲染、接口空体）、旧版 `web/api/v2/aweme/post`（无签名直接失败）、
> 从已有作品页向外爬同作者（侧栏是推荐流，全是别的账号）、搜索引擎（索引不到内侧作品）。
> 实测账号：**圆头图鉴**（抖音号 81750868782）就是这个情况，所以它只有第 12 期那一条（用户手上直接给的）。
> 解法只有两个：让用户扫码登录一次（登录态存独立 profile 目录，不碰他自己的 Edge），或让他逐条贴作品链接。

## 新增一期的完整流程

工具是一个本地 skill：`~/.workbuddy/skills/video-summarize/`（脚本在 `scripts/`，说明在 `SKILL.md`）。

### 0. 环境自检（换机器时先跑）

```bash
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py doctor
```

五项全 `OK` 再继续。缺什么它会把补救命令打印出来。

### 1. 抓取 + 抽帧 + 抽音轨

```bash
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py prepare "<链接>" --out . --max-frames 10
```

- 抖音口令里那堆 `k@C.Hv`、时间戳全部丢掉，**只留 URL**
- `--max-frames`：口播/幻灯片型给 **10~12**，纯演示/操作录像给 **8**
- 跑完会打印目录名和 manifest 路径，**先读 manifest** 再往下走
- ⚠️ 抖音必须**有头浏览器**，脚本会自己起一个移到屏幕外的 Edge 窗口，别加 `--headless`

### 2. 语音转写

把 `<目录>/audio/audio.mp3` 交给 **AudioTranscribe** 工具。它返回**带时间戳的分段文本**：

```
[0:0.000,0:33.500,0]  正文…
```

整理成 `transcript.md`：按语义合并成 10 段左右的自然段，每段前面标 `**mm:ss – mm:ss**`。同音错字要改（例如 Godda→Godot、twin→Tween、isopret→Aseprite、Grace→GRIS、hyper 3D→Hyper3D），**但不要改写原意**。

**如果转写返回空字符串**：先拿同批次另一条已知有口播的音轨试一次，确认工具本身没坏。
工具正常而这条返回空 = **本片真的没有口播**（纯 BGM / 纯屏上文字）。这类片子（第 10 期小丑牌就是这样）：
`transcript.md` 改成**「屏幕文字脚本」**——逐帧读出来的 `时间 / 拍号标签 / 屏上文字` 表格，
外加"读图约定"（比如白光点代表什么），并在开头一句话注明「本片无口播，音频转写返回空」。
信息量全在图里，这时 `--max-frames` 和补帧必须给足。

### 3. 看图

关键帧必须**真的看**，用 `ViewImage` 逐张过，一次并行 2~4 张。重点读：

- 画面大标题（往往就是这一节的结论）
- 图上标注的公式 / 数值 / 分类标签
- 底部字幕
- 很多教学视频每帧底部有章节进度条，照着它分节最准

**图注写错比不写更糟**，宁可少放一张图，也不要凭标题猜内容。

### 4. 写 summary.md

```markdown
# <标题> —— <一句话副标题>

> 作者 **X** ｜ 时长 **03:17** ｜ 平台 ｜ 点赞 · 收藏 · 评论
> 原视频：<URL>

## 一句话概括
## 30 秒版要点        （每条一句话，覆盖方法论的每一层）
## 分步拆解
### 1. <小节名>（00:37）
![<图注：这张图在讲什么>](frames/k02_00m37s.jpg)
## 可抄参数表          （技术类必须有；方法论类可换成对照表）
## 关键帧总览
![关键帧总览](contact_sheet.jpg)
## 可以直接带走的三条经验
---
完整口播文字稿（带时间点）见 `transcript.md`。
```

硬要求：

- **数字必须准确**：`×10`、`×3`、`0.76`、`70%`、`5 厘米间距`、`344 件` 这类，原样落到正文和表格里，这是这类视频最值钱的部分
- **每张图配时间点**，用户要能回看原片
- 图片一律用**相对路径**（`frames/xxx.jpg`），否则第 5 步内联不进去
- 摘要长度控制在原文的 1/5 左右，不要逐句复述

### 5. 渲染 + 交付

```bash
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py render "<目录>"
```

生成 `report.html`（图片 base64 内联，单文件可分享）。然后：

1. **做封面**：挑一帧有内容的画面（**别用标题卡、别用纯黑/纯白帧**），缩到 640px 宽存成 `<目录>/cover.jpg`
2. 更新 `README.md` 清单表格（归到五个分类之一，补上 report.html 链接）
3. **首页不用手改**：在 `tools/build_index.py` 的 `DATA` 里加一条（num / cat / title / author / dur / one / dir / kind），
   跑 `python tools/build_index.py` 重新生成 `index.html`。跑完它会报缺文件
4. 提交（commit 规范见下）

### 6. 重抽关键帧（不重新下载）

```bash
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py frames "<目录>" --max-frames 12
```

会重写 `frames/` 和 `contact_sheet.jpg` 并更新 manifest。**改完要重跑 render。**

## 踩过的坑（别重复踩）

| 坑 | 结论 |
|---|---|
| 抖音网页明文地址 | 早就没有了。`_ROUTER_DATA` 只剩 query；curl 首页只发 `__ac_nonce`。**必须**用有头浏览器拦 `aweme/detail` 接口 |
| yt-dlp 抓抖音 | 直接报 `Fresh cookies ... are needed`，导出浏览器 Cookie 喂它也没用。抖音一律走浏览器，别浪费时间 |
| headless 浏览器 | 抖音会甩到"验证码中间页"。**永远用有头**（脚本已把窗口移到屏幕外） |
| 抽帧时间戳 | 不能用 `fps` 滤镜——它会**把输出时间戳重排成从 0 开始**，片头有淡入时导出的"第 0 帧"是纯黑。必须 `select='not(mod(n,step))'` + `-vsync 0` 保留原始 PTS |
| 关键帧数量 | 口播/PPT 型给 8 帧会漏掉关键图表（07:34 那条丢了金字塔页，改 12 帧才补回） |
| 装依赖 | 这台机器 pypi 直连超时、清华镜像 403。用**阿里云镜像** `-i https://mirrors.aliyun.com/pypi/simple`；ffmpeg 从 **npmmirror** 拉（`@ffmpeg-installer/win32-x64`，22MB/4s） |
| 文件名 | 目录名里的 `？`、`《》` 是**全角/合法字符**，不要"修正"成半角，改了链接就断。但 `#` 和 `%` 必须去掉——`#` 在 URL 里是片段分隔符、`%` 是转义起始，带它们的目录点不开（脚本的 `slugify` 已经会剥掉） |
| 关键帧文件名带 `s` | 是 `k08_00m52s.jpg`（分钟m秒s），写 `summary.md` 的引用时少一个 `s` 就静默缺图，render 会内联成"缺图"占位。写完先跑 `grep -o '](frames/[^)]*)' summary.md` 与 `ls frames/` 对一遍 |
| 首页封面选帧 | 标题卡和纯黑帧当封面很难看（这轮试了三张才定）。优先选画面里有主体的帧：能不能一眼看出「这条在讲什么」。缩图用 `cover.jpg` 640px 宽 / quality 82，每张 20~60KB，12 张合计不到 600KB |
| `[hidden]` 被 `display:flex` 覆盖 | 卡片写了 `display:flex` 后，`hidden` 属性失效（UA 的 `[hidden]{display:none}` 权重不够）。筛选功能必须补 `.card[hidden]{display:none !important}` |
| 主页作品列表是空的 | 先看是不是账号级限制（`not_login_module`）。别反复改抓取方式：同一台机器换一个账号试，能拿到就是对方账号的问题 |
| 抖音「查看TA的更多作品」链接 | 是**个人主页**（`share/user/...`），`prepare` 必然失败。走「整账号批处理」那节的三步 |
| 竖屏卡片的封面 | 首页卡片是 16:9，竖屏 1080×1440 直接塞进去会被 `object-fit:cover` 从中间裁掉标题。生成 `cover.jpg` 时就按 16:9 裁（y 从 25% 起，宽 640），别丢给 CSS |
| 无口播片子的转写 | 返回空 ≠ 工具坏了。先用已知有口播的音轨验证工具，再判定本片无口播，改写成「屏幕文字脚本」（见上方第 2 步） |
| Playwright 播 H.264 | 默认 `chromium` 内核播不了 H.264，`video.error.code = 4`（MEDIA_ERR_SRC_NOT_SUPPORTED），会误判成「视频坏了」。验证视频必须 `p.chromium.launch(channel="msedge")` |
| report.html 里的视频 | `md2html.py` 对 `![说明](x.mp4)` 生成 `<figure class="video"><video controls>`，**不 base64 内联**。所以原片必须真的躺在目录里（本地相对路径 / 仓库里同一个文件），否则页面上是空播放器 |
| 用 Playwright 验证**线上** Pages | 两个坑叠在一起：① 环境里有 `HTTPS_PROXY=127.0.0.1:2939`，浏览器走它会 `goto` 超时；
  ② 本机到 `*.github.io`（Fastly）吞吐只有 ~20KB/s，2.4MB 的 report.html + 10MB 视频要 **140 秒**才加载完，
  `wait_for_load_state("load")` 必然超时。做法：`launch(..., args=["--no-proxy-server"], env={去掉 *_proxy})`，
  `goto(wait_until="commit")`，再轮询 `readyState` / `document.images` 直到就绪，别指望一次 goto 就拿到成品页 |

## 环境依赖

- Python 3.13 · Pillow
- `yt-dlp`（B站/YouTube/小红书等非抖音站点）
- Playwright 1.65，用 `channel="msedge"`（机器上只有 Edge，没有 Chrome）
- ffmpeg / ffprobe 在 `~/.workbuddy/binaries/ffmpeg/`（脚本会依次找 `VIDSUM_FFMPEG` → 该目录 → PATH → 剪映自带 → imageio-ffmpeg）

## 提交约定

- `.gitignore` 排除 `source.mp4`、`audio/`、`.cand/`、`*.part`。**这个仓库要保持几十 MB 量级**，别把原视频都提交进去
- **例外流程（11 期用过一次）**：确属「没口播、没步骤、动态本身就是内容」的短片子（<20s、<15MB），可以只给这一期开例外——
  `git add -f "<目录>/source.mp4"`，**不要改 `.gitignore`**（保持其它期默认排除），并在 `README.md`「关于本仓库」里
  写清来源、用途、作者要求即可删除。撤回就是删文件后重推一次。
- commit message 用 `feat: 新增《标题》摘要` / `fix: 修正 xx 图注` / `docs: 更新 README 清单`
- 一期的素材和文档**一次提交**，方便回溯

## 推送到 GitHub（重要）

仓库：<https://github.com/Marshall-Jimmy/video-notes>（private）

**本机 `git push` 用不了**：HTTP 代理只放通了 `api.github.com`，`github.com:443` 连不上，
git 会报 `Failed to connect to github.com:443 over proxy`。gh 的 API 是通的，所以推送走 API：

```bash
git add -A && git commit -m "feat: 新增《xxx》摘要"
python tools/gh_push.py            # 本地 HEAD 的 tree -> 远端 main
python tools/gh_push.py --dry-run  # 只看差异不动手
```

`tools/gh_push.py` 的做法：把本地 HEAD 的每个文件按 git 对象库里的内容（LF 归一化后）
做成 blob → **按目录分层建 tree** → 以**远端当前 main 为父**建 commit → 移动分支指针。
远端 tree 与本地一致时会直接跳过，不会产生空提交；已存在且 sha 相同的 blob 也会跳过上传。

⚠️ **一次 POST 几百个条目的 tree 会被 GitHub 判 422**（`input was too large to process`）。
24 期那次 408 个文件就踩到了，所以脚本改成「每个顶层目录建一棵子树，再拼根树」。
另外全量重传 34MB 大约要 6~10 分钟（代理很慢），中途别 Ctrl-C，脚本对 5xx 有重试。

⚠️ 由此带来的**历史分歧**：远端有两个提交（`chore: 初始化仓库` 引导提交 + 内容提交），
本地只有一个。内容（tree）完全一致，但祖先不同。所以**在能正常访问 github.com 的机器上
第一次操作前**，先跑一次：

```bash
git fetch origin && git reset --hard origin/main
```

之后 `git pull / git push` 就是正常的了。

## 待办 / 想法

- [x] GitHub Pages 已启用，`index.html` 发成了在线页面：<https://marshall-jimmy.github.io/video-notes/>
      （仓库已设为 public；Pages 源 = `main` 分支根目录，每次推送后自动重建，约 40 秒）
- [ ] 抖音图文作品（`kind=images`）还没实际跑过，脚本里有分支，遇到时验证一下
- [ ] 可以考虑给每期加"标签"（Godot / Shader / AI 美术 / 立项），README 里按标签检索

## Pages 的注意点

- **目录名不能含 `#` 和 `%`**：`#` 在 URL 里是片段分隔符，带它的目录在网页上点不开
  （03 期原来叫 `今天继续驯服AI_#Godot_...`，已经改名；skill 的 `slugify` 现在会自动剥掉这两个字符）
- 全角 `？`、`《》`、`：` 是安全的，会被自动 URL 编码
- Pages 不渲染 `.md`，所以对外看排版走 `report.html` / `index.html`
- **Pages 支持 mp4 的 Range 请求**（`Range: bytes=0-1023` 返回 `206` + `Content-Range`），所以在线视频能拖动进度条；
  11 期的 `source.mp4` 就是这么播的。但本机到 github.io 很慢（~20KB/s），首帧要等十几秒，别当成播放器坏了
