# 视频笔记 · 游戏开发 & AI 美术

把抖音（以及 B 站、YouTube、小红书等）的视频链接，抓成**结构化摘要 + 带时间点的完整文字稿 + 关键帧截图**，产物统一放在这个仓库里持续更新。

内容以**游戏开发技术**和**AI 辅助美术/立项**为主，都是我自己觉得值得回看的视频。

**在线阅读：[marshall-jimmy.github.io/video-notes](https://marshall-jimmy.github.io/video-notes/)** ← 带图排版的报告页都在这

---

## 怎么读

每期一个目录 `<标题>_<作品ID>/`，里面固定这几个文件：

| 文件 | 用途 |
|---|---|
| `report.html` | **优先看这个**。单文件网页，图片已内联，双击/下载就能看，排版好读 |
| `summary.md` | 纯文本摘要。分「一句话概括 / 30 秒要点 / 分步拆解 / 参数表 / 三条经验」 |
| `transcript.md` | 带时间点的完整口播稿，想核对原话时看 |
| `contact_sheet.jpg` | 关键帧拼图，一眼看完全片 |
| `frames/` | 关键帧原图，文件名带时间点（如 `k04_01m21s.jpg`） |
| `manifest.json` | 元信息索引：作者、时长、点赞收藏、每帧时间点、音频路径 |
| `cover.jpg` | 首页卡片缩略图（640px 宽，从某一帧缩出来） |
| `source.mp4` | 原视频。**默认不入库**（见下），只有第 11 期带了一个，网页里能直接播 |

> `source.mp4`（原视频）和 `audio/`（音轨）默认**不入库**——十几条加起来 145MB，随时能用 `vidsum prepare` 重新抓。
> 唯一的例外是 **11 期《Fable 5.2 的油彩极光》**：那条片子只有 18 秒、10MB，没有口播也没有步骤可复述，
> 动态的笔触视差本身就是内容，所以原片随期入库，`report.html` 里可直接播放。

## 已整理的视频

### 技术实现

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 01 | [让火焰烧起来 ·《五星地牢》开发日志 04](让火焰烧起来_《五星地牢》开发日志04_分享我正在制作的游戏《五_7689158160245973672/summary.md) | babyunko | 03:17 | 不靠贴图动画：每像素一个数值，两层滚动噪声把轮廓推到 0 附近，正数显示负数透明 |
| 02 | [2D 游戏中的雪天效果 DEV LOG 05](2D游戏中的雪天效果_DEV_LOG.05_本期主要是讨论一下在_7683890555486506255/summary.md) | Mushreb | 04:00 | 粒子归粒子、积雪归 shader：噪波 + Step 阈值当蒙版，阈值就是积雪厚度 |
| 03 | [今天继续驯服 AI（PageKit）](今天继续驯服AI_Godot_游戏开发_五星地牢_uik_7703573494676899008/summary.md) | babyunko | 03:18 | Godot 太自由 → AI 每个页面写一套动画；用 UIKit 式转场协议把动画收进一个类 |
| 08 | [拒绝生硬过渡：画出完美的像素渐变](拒绝生硬过渡！一招教你画出完美的像素渐变_游戏_游戏开发_独立游_7649641269047708934/summary.md) | 画生 | 00:31 | 像素画不要平滑渐变，用抖色：中间密、两侧疏，靠"点的密度"造中间色 |
| 09 | [在 Godot 里做"死亡细胞"风格的像素三渲二](在Godot中实现“死亡细胞”风格的像素三渲二_插件地址：_gi_7629651285154762019/summary.md) | 游画大叔 | 04:50 | 3D 模型 + SubViewport + 一次 nearest 降采样 + 批量抽帧 = 像素动画 |
| 25 | [格挡机制拆解：只狼 vs 影之刃零](vibe知识大赏_拆解两大动作游戏的基础格挡机制_vibe知识大_7705248033784532262/summary.md) | 像素小宝 | 06:48 | 判定分完美/普通两层；影之刃零弹开后送 300ms 承接、只狼弹开即关窗口，窗口长度就是两种手感 |
| 26 | [格挡特效：十层叠出一次撞击](vibe知识大赏_游戏里的格挡特效是怎么做的？含自制工具_vib_7709461834763341110/summary.md) | 像素小宝 | 03:35 | 星芒定爆点、细光顺两刀交叉方向劈出、焦点光源照亮刀与地，再补火花/黑烟/铁片/热浪 |
| 27 | [刀光是怎么做出来的](vibe知识大赏_游戏里的刀光是怎么做的？含自制工具_vibe知_7707140973536529702/summary.md) | 像素小宝 | 03:23 | 扇形只是载体：形状定轮廓、斑驳顺着刀流啃边、高光单独一层、消散从尾巴烂掉 |
| 28 | [一段视频怎么变成游戏出招](vibe知识大赏_一段视频怎么就变成游戏出招了？_vibe知识大_7701153820004420907/summary.md) | 像素小宝 | 04:26 | 动捕只管身体，武器用「10 帧摆位 → 5 帧核对 → 2 帧收口」把误差从 36.9° 压到 2.3° |
| 29 | [不花 token 的视频动补](不消耗大语言TOKEN实现视频动补_AI新星计划_抖音前沿科技首_7699417077941144851/summary.md) | 像素小宝 | 02:30 | 本地训一次 DINOv2（39:52），让生成视频逐帧回归关节位置，10 分钟拟合出带武器的骨骼 |
| 34 | [纯聊天用 Blender + UE5 做 3D 角色](vibe知识大赏_纯聊天用blender和虚幻5制作3D角色_v_7692768812944428303/summary.md) | 像素小宝 | 04:40 | 出图→Tripo 智能网格→Blender 全对话组装→UE5 种毛绑权重；最难的是衣服的双层权重 |
| 39 | [《丝之歌》的图形技术拆解](《空洞骑士_丝之歌》的图形技术到底有多强？来听深度拆解!_BV1WGYv6oEyC/summary.md) | 游戏设计哈基米 | 28:25 | 背景只有 640×360、视差靠透视相机、后处理一半是精灵图假扮；色带的元凶在辉光贴图，正解是透明着色器里一行 IGN |

### 视觉参考

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 11 | [Fable 5.2 的油彩极光](Fable_5.2_渲了片油彩极光，提着灯就能走进去_整片夜空都_7706862109681847552/summary.md) | 阿提笔记 | 00:18 | 全场景厚油彩笔触、极光约 4 万笔刷、笔触钉在几何上随视差动；一盏提灯把人从雪松林牵到小屋门口，推门进室内。**这条带原片** |
| 32 | [纯 AI 制作 3D 动作游戏](vibe游戏大赏_纯AI制作3D动作游戏_ai新星计划_抖音前沿_7698143523928853794/summary.md) | 像素小宝 | 04:25 | 同一座中式祠堂的 2D 版与 3D 版对照，全程没碰 UE5 / Blender，一场潮祭人偶 Boss 战实机 |

### 方法论与 AI 协作

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 04 | [AI 游戏美术立项：先有画风还是先有玩法？](AI游戏美术立项：先有画风还是先有玩法？_做游戏美术到底先画什么_7692132863755537718/summary.md) | 野路子游戏车间 | 07:34 | 三个入口（题材/画风/形象）没有高下，金字塔是看别人作品的放大镜 |
| 05 | [AI 做的场景为什么一眼假？](AI_做的场景为什么一眼假？_上期讲了_AI_怎么从零搭出一个游_7710984439119340518/summary.md) | 糯米鱼丸（Ai版） | 06:36 | 「假」是四个问题：东西太少、太新、摆得太整齐、光没来源 |
| 06 | [AI 游戏美术：风格 ≠ 画风](AI游戏美术-风格≠画风：游戏的美术风格怎么确定？_美术风格不等_7695768004130344202/summary.md) | 野路子游戏车间 | 04:48 | 美术风格 = 题材元素 × 感受调性 × 表现技法，「画风」只住在第三层 |
| 07 | [4 招抢救 AI 半成品](4招教你抢救AI半成品！零基础可照抄！_AI_给的半成品总差点意_7709727096804887846/summary.md) | tp 制造好游戏 | 03:51 | 先定位哪块不满意 → 让 AI 反问 → 说清喜恶并沉淀 taste 文档 → 多 AI 交叉验收 |
| 30 | [最强的大模型能把 K 帧做到什么程度](vibe知识大赏_最强的大模型能把K帧做到什么程度？_vibe知_7696575858814749967/summary.md) | 像素小宝 | 03:24 | Codex 逐帧贴轮廓烧掉两周和 20× 额度，Claude 改读关节轨迹整段拟合，零手 K 做出猫的走跑 |
| 31 | [用 AI 200 天做一个 3D 场景](vibe游戏大赏_用AI200天制作一个3D场景_vibe知识大_7700025435245038911/summary.md) | 像素小宝 | 05:34 | 一句话生成的主体 40 分钟可走，剩下 199 天都在把代码模型换成实拍细节与 AI 贴图 |
| 33 | [Seedance 帮我把 Boss 动起来](seedance帮我做3D人物动画_vibecoding_vib_7693371797596687667/summary.md) | 像素小宝 | 04:07 | 3 张关键 Pose 让 Seedance 演 15 秒，再交给 Opus / Astra 重定向成骨骼；2.5 版会偷偷拉近镜头 |
| 35 | [三个月后对 AI 做帧动画的总结](vibecoding大赏_三个月后对AI做帧动画的总结_vibe_7669549214266936617/summary.md) | 像素小宝 | 06:30 | 细节是负债：先缩到游戏尺寸做减法，参考要像同一台固定机位，超框的武器用 frametuner 补帧 |

### 音乐与体验拆解

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 10 | [为什么小丑牌的音乐停不下来](为什么小丑牌的音乐停不下来_音乐_科普_小丑牌_vibecodi_7702320718889856107/summary.md) | Casoline | 01:16 | 主题曲是 7/4、分成 2+3+2，比两小节 4/4 **少一拍**，所以每圈都在你以为要落地时被推进下一圈 |
| 36 | [大语言模型生成音乐为何如此难听](vibe知识大赏_大语言模型生成音乐为何如此难听？_vibe知识_7693653387555949851/summary.md) | 像素小宝 | 04:12 | LLM 只吐文字、听不见声音，代码合成只剩正弦和噪声；解法是 AI 写谱、42 种 CC0 真乐器采样发声 |
| 37 | [Claude 和 Codex 怎么写歌](vibe知识大赏_claude和codex分别是如何写歌的？_v_7694291403769171250/summary.md) | 像素小宝 | 04:42 | 同一首原曲：Codex 铺底加鼓，Claude 先扒谱再拆成单音符重拼；人声 54 个音自录 10 分钟 |
| 38 | [用 AI 生成游戏音效](vibe游戏大赏_用AI生成游戏音效_vibe游戏大赏_ai新星_7698599857560243482/summary.md) | 像素小宝 | 03:37 | 单层音效靠豆包 Seed Audio 逐条磨再对齐动作帧；过场拿无声成片当参考视频重生成，画面不变只加声音 |


### 世界观盘点

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 12 | [盘点八种朋克世界观](盘点八种朋克世界观_盘点八种朋克世界观_盘点_科普_朋克世界观_7713549614804258074/summary.md) | 圆头图鉴 | 03:45 | 八种都是同一个公式：一个历史时代 + 一项被推到极致的技术 + 一个治不好的矛盾；附八种对照表和代表作清单 |

### 审美积累（TJ Design Studio）

同一个系列 12 期，每条 16~30 秒，**全部没有口播**（只有配乐），信息全在画面卡片上：
一期 8 张（人物系列 10 张）卡片，每张 1.5~2.5 秒，写清「名字 / 英文 / 时期 / 三行定义 / 环绕参考图」。
所以这 12 期的 `transcript.md` 都是**画面时间轴**，`summary.md` 按卡片逐张还原——等于把这套「审美词典」抄成了文字。

| # | 视频 | 作者 | 时长 | 一句话 |
|---|---|---|---|---|
| 13 | [西方美术史八段](你认识多少种艺术风格？_古希腊艺术：追求理想化的人体比例与和谐秩_7699320859358388389/summary.md) | TJ Design Studio | 00:16 | Ep01｜古希腊→拜占庭→文艺复兴→巴洛克→浪漫→现实→印象→后印象，文艺复兴解决空间、巴洛克解决情绪、印象派解决光 |
| 14 | [从分离派到波普](你认识多少种艺术风格？_维也纳分离派_7699742270782275237/summary.md) | TJ Design Studio | 00:16 | Ep02｜现代艺术八次造反：先交出颜色，再交出形体，最后连「作者」也交出去 |
| 15 | [前卫到当代的八个转向](你认识多少种艺术风格？_俄罗斯先锋艺术：20世纪初俄国前卫实验，_7700152936567706618/summary.md) | TJ Design Studio | 00:16 | Ep03｜《黑方块》→ 风格派 → 光效与空间 → 贫穷 → 街头 → 大地 → 日本当代 → 非洲当代，载体一路迁移 |
| 16 | [中国艺术的八个入口](你认识多少种艺术风格？_早期青铜艺术：中国青铜时代大致对应夏商周_7700590118519890875/summary.md) | TJ Design Studio | 00:16 | Ep04｜青铜、敦煌、山水、瓷器、书法、戏曲、园林、年画；三组线是礼与信仰、文人与笔墨、生活与器物 |
| 17 | [建筑史八站](你认识多少种艺术风格？_古埃及建筑：以金字塔、神庙为代表，追求永_7701274076630879514/summary.md) | TJ Design Studio | 00:16 | Ep05｜三次结构革命：石头堆叠、拱与穹顶、骨架与填充；看建筑先看它往哪儿长 |
| 18 | [近现代建筑八种](你认识这些建筑风格吗？_新艺术运动建筑：19世纪末源于比利时，摒_7701649407029446073/summary.md) | TJ Design Studio | 00:16 | Ep06｜一部装饰退场史：新艺术把装饰做成曲线，包豪斯说不要装饰，粗野主义连表皮都不要 |
| 19 | [十位画家如何画孤独](这些艺术家如何描绘孤独？_01._阿梅代奥·莫迪里阿尼_Amed_7702020823481894009/summary.md) | TJ Design Studio | 00:30 | Ep07｜抹掉脸、掏空空间、用结构隔开、用颜色压住——孤独是十种构图，不是一种情绪 |
| 20 | [十位画家如何画生命](艺术家如何描绘生命？_沃特豪斯：英国维多利亚时代画家，早期以古典_7702410647816597139/summary.md) | TJ Design Studio | 00:30 | Ep08｜故事、笔触、颜色、身体：十位画家给出十种证明「活着」的方式 |
| 21 | [数字怀旧八种](这些艺术风格你认识吗？_01._千禧年未来主义｜Y2K_美学_7705355135936957731/summary.md) | TJ Design Studio | 00:16 | Ep09｜Y2K 到 Web 1.0，八种都把技术限制当风格：面数不够就低多边形，色彩不够就像素 |
| 22 | [核类美学八种](这些艺术风格你都认识吗_核类美学_·_Core_Aestheti_7708005846505391013/summary.md) | TJ Design Studio | 00:16 | Ep10｜日常场景 + 一处不对劲：后室是办公室、池核是泳池、荒原核是城市，核类卖的不是美是不安 |
| 23 | [朋克八种](这些艺术风格你都认识吗_1._原子朋克_—_Atompunk_7708405234318246778/summary.md) | TJ Design Studio | 00:16 | Ep11｜公式：一个年代 + 一项推到极致的技术 + 一个治不好的矛盾；区别在动力源、材质与政治底色 |
| 24 | [幻想视觉美学八种](这些艺术风格你认识吗_1._Dark_Art_Deco｜暗黑装饰_7710471301564020721/summary.md) | TJ Design Studio | 00:16 | Ep13｜巨物 + 渺小的人 + 消失点；巨构是「人类真了不起」，巨物恐惧是「人类真不算什么」 |

报告页（**在线看**，图片已内联，手机也能开）：

**<https://marshall-jimmy.github.io/video-notes/>**

- [01 · 火焰特效](https://marshall-jimmy.github.io/video-notes/让火焰烧起来_《五星地牢》开发日志04_分享我正在制作的游戏《五_7689158160245973672/report.html)
- [02 · 雪天效果](https://marshall-jimmy.github.io/video-notes/2D游戏中的雪天效果_DEV_LOG.05_本期主要是讨论一下在_7683890555486506255/report.html)
- [03 · PageKit](https://marshall-jimmy.github.io/video-notes/今天继续驯服AI_Godot_游戏开发_五星地牢_uik_7703573494676899008/report.html)
- [04 · 美术立项](https://marshall-jimmy.github.io/video-notes/AI游戏美术立项：先有画风还是先有玩法？_做游戏美术到底先画什么_7692132863755537718/report.html)
- [05 · AI 场景优化](https://marshall-jimmy.github.io/video-notes/AI_做的场景为什么一眼假？_上期讲了_AI_怎么从零搭出一个游_7710984439119340518/report.html)
- [06 · 风格 ≠ 画风](https://marshall-jimmy.github.io/video-notes/AI游戏美术-风格≠画风：游戏的美术风格怎么确定？_美术风格不等_7695768004130344202/report.html)
- [07 · 4 招抢救半成品](https://marshall-jimmy.github.io/video-notes/4招教你抢救AI半成品！零基础可照抄！_AI_给的半成品总差点意_7709727096804887846/report.html)
- [08 · 像素渐变](https://marshall-jimmy.github.io/video-notes/拒绝生硬过渡！一招教你画出完美的像素渐变_游戏_游戏开发_独立游_7649641269047708934/report.html)
- [09 · 像素三渲二](https://marshall-jimmy.github.io/video-notes/在Godot中实现“死亡细胞”风格的像素三渲二_插件地址：_gi_7629651285154762019/report.html)
- [10 · 小丑牌的音乐](https://marshall-jimmy.github.io/video-notes/为什么小丑牌的音乐停不下来_音乐_科普_小丑牌_vibecodi_7702320718889856107/report.html)
- [11 · 油彩极光（含原片）](https://marshall-jimmy.github.io/video-notes/Fable_5.2_渲了片油彩极光，提着灯就能走进去_整片夜空都_7706862109681847552/report.html)
- [12 · 八种朋克世界观](https://marshall-jimmy.github.io/video-notes/盘点八种朋克世界观_盘点八种朋克世界观_盘点_科普_朋克世界观_7713549614804258074/report.html)
- [13 · 西方美术史八段](https://marshall-jimmy.github.io/video-notes/你认识多少种艺术风格？_古希腊艺术：追求理想化的人体比例与和谐秩_7699320859358388389/report.html)
- [14 · 从分离派到波普](https://marshall-jimmy.github.io/video-notes/你认识多少种艺术风格？_维也纳分离派_7699742270782275237/report.html)
- [15 · 前卫到当代的八个转向](https://marshall-jimmy.github.io/video-notes/你认识多少种艺术风格？_俄罗斯先锋艺术：20世纪初俄国前卫实验，_7700152936567706618/report.html)
- [16 · 中国艺术的八个入口](https://marshall-jimmy.github.io/video-notes/你认识多少种艺术风格？_早期青铜艺术：中国青铜时代大致对应夏商周_7700590118519890875/report.html)
- [17 · 建筑史八站](https://marshall-jimmy.github.io/video-notes/你认识多少种艺术风格？_古埃及建筑：以金字塔、神庙为代表，追求永_7701274076630879514/report.html)
- [18 · 近现代建筑八种](https://marshall-jimmy.github.io/video-notes/你认识这些建筑风格吗？_新艺术运动建筑：19世纪末源于比利时，摒_7701649407029446073/report.html)
- [19 · 十位画家如何画孤独](https://marshall-jimmy.github.io/video-notes/这些艺术家如何描绘孤独？_01._阿梅代奥·莫迪里阿尼_Amed_7702020823481894009/report.html)
- [20 · 十位画家如何画生命](https://marshall-jimmy.github.io/video-notes/艺术家如何描绘生命？_沃特豪斯：英国维多利亚时代画家，早期以古典_7702410647816597139/report.html)
- [21 · 数字怀旧八种](https://marshall-jimmy.github.io/video-notes/这些艺术风格你认识吗？_01._千禧年未来主义｜Y2K_美学_7705355135936957731/report.html)
- [22 · 核类美学八种](https://marshall-jimmy.github.io/video-notes/这些艺术风格你都认识吗_核类美学_·_Core_Aestheti_7708005846505391013/report.html)
- [23 · 朋克八种](https://marshall-jimmy.github.io/video-notes/这些艺术风格你都认识吗_1._原子朋克_—_Atompunk_7708405234318246778/report.html)
- [24 · 幻想视觉美学八种](https://marshall-jimmy.github.io/video-notes/这些艺术风格你认识吗_1._Dark_Art_Deco｜暗黑装饰_7710471301564020721/report.html)

### 像素小宝 · AI 做游戏（25~38）

同一位作者（抖音 [@像素小宝](https://www.douyin.com/user/MS4wLjABAAAAOdrhQeUfOPjUH3PIw5VJr9uVx5A_qDLfGj8GEW7biqs)）的 14 期教学，
主线是「**用 AI 把动作游戏从零做出来**」：先拆解只狼 / 影之刃零的手感数值，再一路做格挡特效、刀光、动捕转动画、3D 场景与角色，最后连配乐和音效都自己生成。
每期都按口播 + 关键帧整理，数字与参数原样保留。

- [25 · 格挡机制拆解](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_拆解两大动作游戏的基础格挡机制_vibe知识大_7705248033784532262/report.html)
- [26 · 格挡特效](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_游戏里的格挡特效是怎么做的？含自制工具_vib_7709461834763341110/report.html)
- [27 · 刀光](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_游戏里的刀光是怎么做的？含自制工具_vibe知_7707140973536529702/report.html)
- [28 · 视频变出招](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_一段视频怎么就变成游戏出招了？_vibe知识大_7701153820004420907/report.html)
- [29 · 不花 token 的动补](https://marshall-jimmy.github.io/video-notes/不消耗大语言TOKEN实现视频动补_AI新星计划_抖音前沿科技首_7699417077941144851/report.html)
- [30 · 大模型 K 帧](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_最强的大模型能把K帧做到什么程度？_vibe知_7696575858814749967/report.html)
- [31 · 200 天的 3D 场景](https://marshall-jimmy.github.io/video-notes/vibe游戏大赏_用AI200天制作一个3D场景_vibe知识大_7700025435245038911/report.html)
- [32 · 纯 AI 的 Boss 战](https://marshall-jimmy.github.io/video-notes/vibe游戏大赏_纯AI制作3D动作游戏_ai新星计划_抖音前沿_7698143523928853794/report.html)
- [33 · Seedance 做动画](https://marshall-jimmy.github.io/video-notes/seedance帮我做3D人物动画_vibecoding_vib_7693371797596687667/report.html)
- [34 · 纯聊天做 3D 角色](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_纯聊天用blender和虚幻5制作3D角色_v_7692768812944428303/report.html)
- [35 · AI 帧动画总结](https://marshall-jimmy.github.io/video-notes/vibecoding大赏_三个月后对AI做帧动画的总结_vibe_7669549214266936617/report.html)
- [36 · 模型音乐为什么难听](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_大语言模型生成音乐为何如此难听？_vibe知识_7693653387555949851/report.html)
- [37 · Claude 与 Codex 写歌](https://marshall-jimmy.github.io/video-notes/vibe知识大赏_claude和codex分别是如何写歌的？_v_7694291403769171250/report.html)
- [38 · AI 生成音效](https://marshall-jimmy.github.io/video-notes/vibe游戏大赏_用AI生成游戏音效_vibe游戏大赏_ai新星_7698599857560243482/report.html)
- [39 · 丝之歌的图形技术](https://marshall-jimmy.github.io/video-notes/《空洞骑士_丝之歌》的图形技术到底有多强？来听深度拆解!_BV1WGYv6oEyC/report.html)

> GitHub 的仓库文件页不会渲染 HTML，所以报告走 GitHub Pages 发布；`summary.md` 在仓库里点开就是排好版的。

## 新增一期怎么做

整套流程封装成了一个 skill：`~/.workbuddy/skills/video-summarize/`。

```bash
# 1. 抓视频 + 抽关键帧 + 抽音轨（在本仓库根目录执行）
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py prepare "<视频链接>" --out . --max-frames 10

# 2. 语音转写：把 <目录>/audio/audio.mp3 交给 AudioTranscribe 工具
# 3. 用 ViewImage 逐张看 <目录>/frames/*.jpg，照着写 <目录>/summary.md
# 4. 渲染单文件网页
python ~/.workbuddy/skills/video-summarize/scripts/vidsum.py render "<目录>"

# 5. 生成首页封面（把某一帧缩到 640px 宽，存成 <目录>/cover.jpg）
# 6. 在 tools/build_index.py 的 DATA 里加一条，重新生成首页
python tools/build_index.py
```

首页 `index.html` 是**生成的**，别手改——它带封面、分类筛选、关键词搜索和明暗主题，
都是 `tools/build_index.py` 里那张数据表和模板产出的。

给下一个 AI 助手看的完整交接说明在 **[AGENTS.md](AGENTS.md)**，里面记了目录约定、写作规范，以及踩过的坑（抖音必须开有头浏览器、抽帧不能用 `fps` 滤镜等）。

## 关于本仓库

- 摘要与关键帧由 AI 生成后人工校对，**图注和数字都对着原片核过**；口播稿是语音识别，同音错字已按上下文修正
- 视频版权归原作者所有，这里只保留**摘要、关键帧和引用**，用于个人学习
- **唯一例外**：11 期《Fable 5.2 的油彩极光》整条原片随目录入库（`source.mp4`，10MB），因为该片无口播、无步骤，
  18 秒里的笔触视差只能靠视频本身说明。原片来自抖音 [@阿提笔记](https://www.douyin.com/video/7706862109681847552)，
  **版权归原作者，此处为学习用途的引用转载，不作商业使用**；作者若要求下架，删掉该文件重推即可
- 仓库`.gitignore` 排除了 `source.mp4`、`audio/`，所以 clone 下来约 40MB（多出来的就是这 10MB 原片）
