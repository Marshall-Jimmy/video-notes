#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成仓库首页 index.html（单文件、零依赖）。

用法：python tools/build_index.py

新增一期时：在下面的 DATA 里加一条，然后重跑本脚本。
封面图：把该期目录里的某一帧缩到 640px 宽存成 cover.jpg，路径写进 cover 字段。
"""
from __future__ import annotations

import html
import json
import os

UPDATED = "2026-11-30"

# 分类的显示顺序与配色键（配色在模板 CSS 里按 data-cat 定义）
CATS = [
    ("tech", "技术实现"),
    ("method", "方法论与 AI 协作"),
    ("visual", "视觉参考"),
    ("music", "音乐与体验拆解"),
    ("world", "世界观盘点"),
    ("shangmei", "审美积累"),
]

DATA = [
    dict(num="01", cat="tech", title="让火焰烧起来 ·《五星地牢》开发日志 04",
         author="babyunko", dur="03:17",
         one="不靠逐帧贴图：一张白色 PNG 当形状说明书，两层噪声把轮廓推到 0 附近，正数显示、负数透明；只换调色盘就变毒焰与诅咒。",
         dir="让火焰烧起来_《五星地牢》开发日志04_分享我正在制作的游戏《五_7689158160245973672",
         kind="口播稿"),
    dict(num="02", cat="tech", title="2D 游戏中的雪天效果 DEV LOG 05",
         author="Mushreb", dur="04:00",
         one="粒子归粒子、积雪归 shader：噪波 + Step 阈值当蒙版，阈值就是积雪厚度；天上的雪用 GPUParticles2D 随机取 3×3 图集。",
         dir="2D游戏中的雪天效果_DEV_LOG.05_本期主要是讨论一下在_7683890555486506255",
         kind="口播稿"),
    dict(num="03", cat="tech", title="今天继续驯服 AI（PageKit）",
         author="babyunko", dur="03:18",
         one="Godot 太自由 → AI 每个页面写一套动画；借 UIKit 转场协议，只留「上下文 / 执行入口 / 完成回调」三段，收进一个类。",
         dir="今天继续驯服AI_Godot_游戏开发_五星地牢_uik_7703573494676899008",
         kind="口播稿"),
    dict(num="04", cat="method", title="AI 游戏美术立项：先有画风还是先有玩法？",
         author="野路子游戏车间", dur="07:34",
         one="三个入口（题材 / 画风 / 形象）没有高下，金字塔是看别人作品的放大镜，不该用来约束自己的流程。",
         dir="AI游戏美术立项：先有画风还是先有玩法？_做游戏美术到底先画什么_7692132863755537718",
         kind="口播稿"),
    dict(num="05", cat="method", title="AI 做的场景为什么一眼假？",
         author="糯米鱼丸（Ai版）", dur="06:36",
         one="「假」是四个问题：东西太少、太新、摆得太整齐、光没来源。解法是让设定推出资产清单，再按扎堆、落地、交界过渡摆。",
         dir="AI_做的场景为什么一眼假？_上期讲了_AI_怎么从零搭出一个游_7710984439119340518",
         kind="口播稿"),
    dict(num="06", cat="method", title="AI 游戏美术：风格 ≠ 画风",
         author="野路子游戏车间", dur="04:48",
         one="美术风格 = 题材元素 × 感受调性 × 表现技法，「画风」只住在第三层；附「哪些景别值得单独画」的三条判据。",
         dir="AI游戏美术-风格≠画风：游戏的美术风格怎么确定？_美术风格不等_7695768004130344202",
         kind="口播稿"),
    dict(num="07", cat="method", title="4 招抢救 AI 半成品",
         author="tp 制造好游戏 × Rinorsi", dur="03:51",
         one="先定位哪块不满意 → 让 AI 先反问 → 说清喜恶并沉淀 taste 文档 → 多 AI 交叉验收，因为「AI 最大的问题就是谄媚」。",
         dir="4招教你抢救AI半成品！零基础可照抄！_AI_给的半成品总差点意_7709727096804887846",
         kind="口播稿"),
    dict(num="08", cat="tech", title="拒绝生硬过渡：画出完美的像素渐变",
         author="画生", dur="00:31",
         one="像素画不要平滑渐变，用抖色：交界最密、向两侧变疏，靠「点的密度」造中间色，只在颜色少的大图案上用。",
         dir="拒绝生硬过渡！一招教你画出完美的像素渐变_游戏_游戏开发_独立游_7649641269047708934",
         kind="口播稿"),
    dict(num="09", cat="tech", title="在 Godot 里做「死亡细胞」风格的像素三渲二",
         author="游画大叔", dur="04:50",
         one="3D 模型 + SubViewport + nearest 降采样 + 批量抽帧 = 像素动画；nearest 要改三处，漏最后一处就「代码全对但导出还是糊」。",
         dir="在Godot中实现“死亡细胞”风格的像素三渲二_插件地址：_gi_7629651285154762019",
         kind="口播稿"),
    dict(num="10", cat="music", title="为什么小丑牌的音乐停不下来",
         author="Casoline", dur="01:16",
         one="主题曲是 7/4、分成 2+3+2，比两小节 4/4 少一拍，所以每圈都在你以为要落地时被推进下一圈——「再来一局」的听觉版本。",
         dir="为什么小丑牌的音乐停不下来_音乐_科普_小丑牌_vibecodi_7702320718889856107",
         kind="屏幕文字"),
    dict(num="11", cat="visual", title="Fable 5.2 的油彩极光",
         author="阿提笔记", dur="00:18",
         one="整片夜空用厚油彩笔触刷出来，笔触钉在树和山上随视差一起动；一盏提灯把人从雪松林牵到小屋门口，推门进室内。",
         dir="Fable_5.2_渲了片油彩极光，提着灯就能走进去_整片夜空都_7706862109681847552",
         kind="画面时间轴", extra=[("原片", "source.mp4")]),
    dict(num="12", cat="world", title="盘点八种朋克世界观",
         author="圆头图鉴", dur="03:45",
         one="赛博 / 蒸汽 / 废土 / 生物 / 柴油 / 原子 / 发条 / 阳光，八种都是「一个历史时代 + 一项被推到极致的技术 + 一个治不好的矛盾」。",
         dir="盘点八种朋克世界观_盘点八种朋克世界观_盘点_科普_朋克世界观_7713549614804258074",
         kind="口播稿"),
    dict(num="13", cat="shangmei", title="西方美术史八段",
         author="TJ Design Studio", dur="00:16",
         one="Ep01 · 从古希腊到后印象派八站一条线：文艺复兴解决空间，巴洛克解决情绪，印象派解决光。",
         dir="你认识多少种艺术风格？_古希腊艺术：追求理想化的人体比例与和谐秩_7699320859358388389",
         kind="画面时间轴"),
    dict(num="14", cat="shangmei", title="从分离派到波普",
         author="TJ Design Studio", dur="00:16",
         one="Ep02 · 现代艺术的八次造反：先交出颜色，再交出形体，最后连「作者」也交出去。",
         dir="你认识多少种艺术风格？_维也纳分离派_7699742270782275237",
         kind="画面时间轴"),
    dict(num="15", cat="shangmei", title="前卫到当代的八个转向",
         author="TJ Design Studio", dur="00:16",
         one="Ep03 · 从《黑方块》到街头与大地，八站都在回答：艺术还能不能只在画框里。",
         dir="你认识多少种艺术风格？_俄罗斯先锋艺术：20世纪初俄国前卫实验，_7700152936567706618",
         kind="画面时间轴"),
    dict(num="16", cat="shangmei", title="中国艺术的八个入口",
         author="TJ Design Studio", dur="00:16",
         one="Ep04 · 青铜、敦煌、山水、瓷器、书法、戏曲、园林、年画，三组线：礼与信仰、文人与笔墨、生活与器物。",
         dir="你认识多少种艺术风格？_早期青铜艺术：中国青铜时代大致对应夏商周_7700590118519890875",
         kind="画面时间轴"),
    dict(num="17", cat="shangmei", title="建筑史八站",
         author="TJ Design Studio", dur="00:16",
         one="Ep05 · 三次结构革命：石头堆叠、拱与穹顶、骨架与填充；装饰始终在替结构讲话。",
         dir="你认识多少种艺术风格？_古埃及建筑：以金字塔、神庙为代表，追求永_7701274076630879514",
         kind="画面时间轴"),
    dict(num="18", cat="shangmei", title="近现代建筑八种",
         author="TJ Design Studio", dur="00:16",
         one="Ep06 · 一部「装饰退场史」：新艺术把装饰做成曲线，包豪斯说不要，粗野主义连表皮都不要。",
         dir="你认识这些建筑风格吗？_新艺术运动建筑：19世纪末源于比利时，摒_7701649407029446073",
         kind="画面时间轴"),
    dict(num="19", cat="shangmei", title="十位画家如何画孤独",
         author="TJ Design Studio", dur="00:30",
         one="Ep07 · 抹掉脸、掏空空间、用结构隔开、用颜色压住，孤独不是一种情绪而是十种构图。",
         dir="这些艺术家如何描绘孤独？_01._阿梅代奥·莫迪里阿尼_Amed_7702020823481894009",
         kind="画面时间轴"),
    dict(num="20", cat="shangmei", title="十位画家如何画生命",
         author="TJ Design Studio", dur="00:30",
         one="Ep08 · 故事、笔触、颜色、身体：十位画家给出十种证明「活着」的方式。",
         dir="艺术家如何描绘生命？_沃特豪斯：英国维多利亚时代画家，早期以古典_7702410647816597139",
         kind="画面时间轴"),
    dict(num="21", cat="shangmei", title="数字怀旧八种",
         author="TJ Design Studio", dur="00:16",
         one="Ep09 · Y2K 到 Web 1.0，八种都是「把技术限制当风格」：面数不够就低多边形，色彩不够就像素。",
         dir="这些艺术风格你认识吗？_01._千禧年未来主义｜Y2K_美学_7705355135936957731",
         kind="画面时间轴"),
    dict(num="22", cat="shangmei", title="核类美学八种",
         author="TJ Design Studio", dur="00:16",
         one="Ep10 · 日常场景加一处不对劲：后室是办公室，池核是泳池，荒原核是城市——核类卖的不是美，是不安。",
         dir="这些艺术风格你都认识吗_核类美学_·_Core_Aestheti_7708005846505391013",
         kind="画面时间轴"),
    dict(num="23", cat="shangmei", title="朋克八种",
         author="TJ Design Studio", dur="00:16",
         one="Ep11 · 公式都一样：一个年代 + 一项推到极致的技术 + 一个治不好的矛盾；区分靠动力源、材质与政治底色。",
         dir="这些艺术风格你都认识吗_1._原子朋克_—_Atompunk_7708405234318246778",
         kind="画面时间轴"),
    dict(num="24", cat="shangmei", title="幻想视觉美学八种",
         author="TJ Design Studio", dur="00:16",
         one="Ep13 · 巨物 + 渺小的人 + 消失点；巨构是「人类真了不起」，巨物恐惧是「人类真不算什么」。",
         dir="这些艺术风格你认识吗_1._Dark_Art_Deco｜暗黑装饰_7710471301564020721",
         kind="画面时间轴"),
    dict(num="25", cat="tech", title="格挡机制拆解：只狼 vs 影之刃零",
         author="像素小宝", dur="06:48", is_new=True,
         one="判定分完美与普通两层，影之刃零弹开后还送 300ms 承接，只狼弹开即关窗口——窗口长度就是两种相反的手感。",
         dir="vibe知识大赏_拆解两大动作游戏的基础格挡机制_vibe知识大_7705248033784532262",
         kind="口播稿"),
    dict(num="26", cat="tech", title="格挡特效：十层叠出一次撞击",
         author="像素小宝", dur="03:35", is_new=True,
         one="星芒定住爆点、细光顺着两刀交叉方向劈出、焦点光源照亮刀与地面，再补火花、黑烟、铁片和一层无色热浪。",
         dir="vibe知识大赏_游戏里的格挡特效是怎么做的？含自制工具_vib_7709461834763341110",
         kind="口播稿"),
    dict(num="27", cat="tech", title="刀光是怎么做出来的",
         author="像素小宝", dur="03:23", is_new=True,
         one="扇形只是载体：形状图定轮廓、斑驳图顺着刀流啃出边、高光单独一层、消散从尾巴烂掉，最后工具一键随机。",
         dir="vibe知识大赏_游戏里的刀光是怎么做的？含自制工具_vibe知_7707140973536529702",
         kind="口播稿"),
    dict(num="28", cat="tech", title="一段视频怎么变成游戏出招",
         author="像素小宝", dur="04:26", is_new=True,
         one="动捕只给身体，武器按「10 帧摆位 → 5 帧核对 → 2 帧收口」把误差从 36.9° 压到 2.3°，再凑出 4 连击。",
         dir="vibe知识大赏_一段视频怎么就变成游戏出招了？_vibe知识大_7701153820004420907",
         kind="口播稿"),
    dict(num="29", cat="tech", title="不花 token 的视频动补",
         author="像素小宝", dur="02:30", is_new=True,
         one="本地只训一次 DINOv2（39 分 52 秒），让生成视频逐帧回归关节位置，10 分钟拟合出连武器一起捕捉的骨骼动画。",
         dir="不消耗大语言TOKEN实现视频动补_AI新星计划_抖音前沿科技首_7699417077941144851",
         kind="口播稿"),
    dict(num="30", cat="method", title="最强的大模型能把 K 帧做到什么程度",
         author="像素小宝", dur="03:24", is_new=True,
         one="Codex 逐帧贴轮廓烧掉两周和 20× 额度，Claude 改读关节轨迹再整段拟合，零手 K 做出猫的走和跑。",
         dir="vibe知识大赏_最强的大模型能把K帧做到什么程度？_vibe知_7696575858814749967",
         kind="口播稿"),
    dict(num="31", cat="method", title="用 AI 200 天做一个 3D 场景",
         author="像素小宝", dur="05:34", is_new=True,
         one="一句话生成的主体 40 分钟就能走，剩下 199 天都在把代码模型换成实拍细节和 AI 贴图：25 个素材包 + 照玉皇阁重做的神龛。",
         dir="vibe游戏大赏_用AI200天制作一个3D场景_vibe知识大_7700025435245038911",
         kind="口播稿"),
    dict(num="32", cat="visual", title="纯 AI 制作 3D 动作游戏",
         author="像素小宝", dur="04:25", is_new=True,
         one="同一座中式祠堂，5 月的 2D 版和最近的 3D 版前后脚摆在一起；全程没碰 UE5 和 Blender，一场潮祭人偶 Boss 战打到击倒再战。",
         dir="vibe游戏大赏_纯AI制作3D动作游戏_ai新星计划_抖音前沿_7698143523928853794",
         kind="画面时间轴"),
    dict(num="33", cat="method", title="Seedance 帮我把 Boss 动起来",
         author="像素小宝", dur="04:07", is_new=True,
         one="把 Boss 扒成蓝红分色铜人，3 张关键 Pose 让 Seedance 演 15 秒，再交给 Opus / Astra 重定向成骨骼——2.5 版会偷偷拉近镜头。",
         dir="seedance帮我做3D人物动画_vibecoding_vib_7693371797596687667",
         kind="口播稿"),
    dict(num="34", cat="tech", title="纯聊天用 Blender + UE5 做 3D 角色",
         author="像素小宝", dur="04:40", is_new=True,
         one="出图、Tripo 智能网格建模、Blender 全对话组装、UE5 种毛绑权重；最难的是衣服的双层权重，抬手就戳出来。",
         dir="vibe知识大赏_纯聊天用blender和虚幻5制作3D角色_v_7692768812944428303",
         kind="口播稿"),
    dict(num="35", cat="method", title="三个月后对 AI 做帧动画的总结",
         author="像素小宝", dur="06:30", is_new=True,
         one="细节是负债：先缩到游戏尺寸做减法，参考要像同一台固定机位，超出画面的武器用 frametuner 补帧回来。",
         dir="vibecoding大赏_三个月后对AI做帧动画的总结_vibe_7669549214266936617",
         kind="口播稿"),
    dict(num="36", cat="music", title="大语言模型生成音乐为何如此难听",
         author="像素小宝", dur="04:12", is_new=True,
         one="LLM 只吐文字、听不见声音，代码合成只剩正弦和噪声，所以配乐像手机铃声；解法是 AI 写谱、42 种 CC0 真乐器采样发声。",
         dir="vibe知识大赏_大语言模型生成音乐为何如此难听？_vibe知识_7693653387555949851",
         kind="口播稿"),
    dict(num="37", cat="music", title="Claude 和 Codex 怎么写歌",
         author="像素小宝", dur="04:42", is_new=True,
         one="让 AI 只写谱、真乐器发声：同一首原曲，Codex 铺底加鼓，Claude 先扒谱再拆成单音符重拼；人声 54 个音自录 10 分钟。",
         dir="vibe知识大赏_claude和codex分别是如何写歌的？_v_7694291403769171250",
         kind="口播稿"),
    dict(num="38", cat="music", title="用 AI 生成游戏音效",
         author="像素小宝", dur="03:37", is_new=True,
         one="单层音效靠豆包 Seed Audio 一条条磨、再对齐动作帧；过场拿无声成片当参考视频重生成——画面不变只加声音。",
         dir="vibe游戏大赏_用AI生成游戏音效_vibe游戏大赏_ai新星_7698599857560243482",
         kind="口播稿"),
    dict(num="39", cat="tech", title="《丝之歌》的图形技术拆解",
         author="游戏设计哈基米", dur="28:25", is_new=True,
         one="背景只有 640×360、视差靠透视相机、后处理一半是精灵图假扮；色带的元凶在辉光贴图里，正解是透明着色器里一行 IGN。",
         dir="《空洞骑士_丝之歌》的图形技术到底有多强？来听深度拆解!_BV1WGYv6oEyC",
         kind="口播稿"),
]

TPL = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>视频笔记 · 游戏开发 / AI 美术 / 声音与世界观</title>
<meta name="description" content="把视频抓成结构化摘要 + 带时间点文字稿 + 关键帧截图，持续更新。">
<meta name="theme-color" content="#faf9f7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#08080a" media="(prefers-color-scheme: dark)">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%235b54f0'/%3E%3Cstop offset='1' stop-color='%230ea5e9'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='32' height='32' rx='9' fill='url(%23g)'/%3E%3Cpath d='M13 10.5l9 5.5-9 5.5z' fill='white'/%3E%3C/svg%3E">
<style>
:root{
  --bg:#faf9f7; --surface:#ffffff; --surface-2:#f3f1ee;
  --ink:#1a1a1e; --muted:#6f6f78; --faint:#9a9aa3;
  --line:rgba(20,20,26,.09); --line-2:rgba(20,20,26,.16);
  --accent:#5b54f0; --accent-2:#0ea5e9; --accent-soft:rgba(91,84,240,.10);
  --shadow-sm:0 1px 2px rgba(20,20,26,.05),0 4px 12px rgba(20,20,26,.04);
  --shadow:0 1px 3px rgba(20,20,26,.06),0 10px 28px rgba(20,20,26,.07);
  --shadow-lg:0 3px 8px rgba(20,20,26,.07),0 26px 60px rgba(20,20,26,.14);
  --glow-1:rgba(91,84,240,.13); --glow-2:rgba(14,165,233,.11); --glow-3:rgba(236,72,153,.07);
  --radius:20px;
  --c-tech:#2563eb; --c-method:#7c3aed; --c-visual:#0d9488; --c-music:#b45309; --c-world:#be123c; --c-shangmei:#15803d;
}
html[data-theme="dark"]{
  --bg:#08080a; --surface:#121216; --surface-2:#17171d;
  --ink:#f2f2f4; --muted:#a3a3ad; --faint:#6f6f7a;
  --line:rgba(255,255,255,.09); --line-2:rgba(255,255,255,.17);
  --accent:#8b83ff; --accent-2:#38bdf8; --accent-soft:rgba(139,131,255,.16);
  --shadow-sm:0 1px 2px rgba(0,0,0,.5),0 4px 12px rgba(0,0,0,.35);
  --shadow:0 2px 6px rgba(0,0,0,.5),0 14px 34px rgba(0,0,0,.45);
  --shadow-lg:0 4px 12px rgba(0,0,0,.55),0 30px 70px rgba(0,0,0,.6);
  --glow-1:rgba(91,84,240,.26); --glow-2:rgba(14,165,233,.18); --glow-3:rgba(236,72,153,.12);
  --c-tech:#60a5fa; --c-method:#a78bfa; --c-visual:#2dd4bf; --c-music:#fbbf24; --c-world:#fb7185; --c-shangmei:#4ade80;
}
@media (prefers-color-scheme: dark){
  html[data-theme="auto"]{
    --bg:#08080a; --surface:#121216; --surface-2:#17171d;
    --ink:#f2f2f4; --muted:#a3a3ad; --faint:#6f6f7a;
    --line:rgba(255,255,255,.09); --line-2:rgba(255,255,255,.17);
    --accent:#8b83ff; --accent-2:#38bdf8; --accent-soft:rgba(139,131,255,.16);
    --shadow-sm:0 1px 2px rgba(0,0,0,.5),0 4px 12px rgba(0,0,0,.35);
    --shadow:0 2px 6px rgba(0,0,0,.5),0 14px 34px rgba(0,0,0,.45);
    --shadow-lg:0 4px 12px rgba(0,0,0,.55),0 30px 70px rgba(0,0,0,.6);
    --glow-1:rgba(91,84,240,.26); --glow-2:rgba(14,165,233,.18); --glow-3:rgba(236,72,153,.12);
    --c-tech:#60a5fa; --c-method:#a78bfa; --c-visual:#2dd4bf; --c-music:#fbbf24; --c-world:#fb7185; --c-shangmei:#4ade80;
  }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{
  margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif;
  font-size:16px;line-height:1.65;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;
  transition:background .3s ease,color .3s ease;overflow-x:hidden;
}
a{color:var(--accent);text-decoration:none}
::selection{background:var(--accent);color:#fff}
.wrap{max-width:1200px;margin:0 auto;padding:0 28px}

/* ---------- 背景光晕 ---------- */
.glow{position:fixed;inset:-20% -10% auto -10%;height:110vh;z-index:0;pointer-events:none;overflow:hidden}
.glow i{position:absolute;display:block;border-radius:50%;filter:blur(100px);opacity:.72;
  animation:drift 26s ease-in-out infinite alternate}
.glow i:nth-child(1){width:52vw;height:52vw;left:-8vw;top:-14vw;background:var(--glow-1)}
.glow i:nth-child(2){width:44vw;height:44vw;right:-6vw;top:-6vw;background:var(--glow-2);animation-delay:-8s}
.glow i:nth-child(3){width:38vw;height:38vw;left:34%;top:8vw;background:var(--glow-3);animation-delay:-15s}
@keyframes drift{from{transform:translate3d(0,0,0) scale(1)}to{transform:translate3d(3vw,2vw,0) scale(1.08)}}
main,footer{position:relative;z-index:1}

/* ---------- 顶栏 ---------- */
header.top{
  position:sticky;top:0;z-index:60;
  backdrop-filter:saturate(180%) blur(22px);-webkit-backdrop-filter:saturate(180%) blur(22px);
  background:color-mix(in srgb,var(--bg) 88%,transparent);
  border-bottom:1px solid transparent;transition:border-color .25s,background .25s;
}
header.top.stuck{border-bottom-color:var(--line);background:color-mix(in srgb,var(--bg) 96%,transparent)}
.top-in{display:flex;align-items:center;gap:16px;padding:13px 0}
.logo{display:flex;align-items:center;gap:10px;min-width:0;color:inherit}
.mark{width:26px;height:26px;border-radius:8px;flex:0 0 auto;
  background:linear-gradient(135deg,var(--accent),var(--accent-2));
  box-shadow:0 4px 12px var(--accent-soft);position:relative}
.mark::after{content:"";position:absolute;left:10px;top:8px;border-style:solid;
  border-width:5px 0 5px 8px;border-color:transparent transparent transparent #fff}
.brand{display:flex;flex-direction:column;line-height:1.2;min-width:0}
.brand b{font-size:15.5px;font-weight:680;letter-spacing:.01em}
.brand span{font-size:11.5px;color:var(--faint);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.top-spacer{flex:1}
.search{position:relative}
.search input{
  width:min(300px,38vw);padding:9px 36px 9px 34px;
  border:1px solid var(--line-2);border-radius:999px;background:var(--surface);
  color:var(--ink);font-size:13.5px;outline:none;transition:.22s;
}
.search input::placeholder{color:var(--faint)}
.search input:focus{border-color:var(--accent);box-shadow:0 0 0 4px var(--accent-soft);width:min(340px,44vw)}
.search .ico{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:14px;height:14px;color:var(--faint);pointer-events:none}
.search kbd{position:absolute;right:9px;top:50%;transform:translateY(-50%);
  font:600 10.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--faint);
  border:1px solid var(--line-2);border-bottom-width:2px;border-radius:5px;padding:3px 5px;pointer-events:none;transition:opacity .2s}
.search input:focus~kbd{opacity:0}
.icon-btn{display:grid;place-items:center;width:37px;height:37px;flex:0 0 auto;
  border:1px solid var(--line-2);border-radius:50%;background:var(--surface);
  color:var(--ink);cursor:pointer;transition:.22s}
.icon-btn:hover{box-shadow:var(--shadow-sm);transform:translateY(-1px)}
.icon-btn svg{width:16px;height:16px}

/* ---------- 首屏 ---------- */
.hero{padding:clamp(44px,7vw,84px) 0 24px}
.eyebrow{margin:0 0 18px;font-size:11.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;
  color:var(--faint);display:flex;align-items:center;gap:9px}
.eyebrow::before{content:"";width:22px;height:1px;background:var(--line-2)}
h1{margin:0 0 20px;font-size:clamp(30px,5.2vw,52px);line-height:1.12;letter-spacing:-.035em;font-weight:720}
h1 em{font-style:normal;background:linear-gradient(102deg,var(--accent) 8%,var(--accent-2) 92%);
  -webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.06em}
.lede{margin:0;max-width:56ch;font-size:clamp(14.5px,1.5vw,16.5px);color:var(--muted);line-height:1.72}
.lede b{color:var(--ink);font-weight:600}
.stats{margin:30px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:10px 0;font-size:13px;color:var(--muted)}
.stats li{display:flex;align-items:baseline;gap:6px;padding:0 18px;border-left:1px solid var(--line)}
.stats li:first-child{padding-left:0;border-left:none}
.stats b{color:var(--ink);font-size:15px;font-weight:680;font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.stats li a{color:var(--muted);border-bottom:1px solid var(--line-2)}
.stats li a:hover{color:var(--accent);border-color:var(--accent)}

/* ---------- 筛选 ---------- */
.filters{position:sticky;top:59px;z-index:50;padding:16px 0 14px;margin-top:6px;
  background:transparent;border-bottom:1px solid transparent;transition:background .25s,border-color .25s}
.filters.stuck{background:color-mix(in srgb,var(--bg) 93%,transparent);
  backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);
  border-bottom-color:var(--line)}
.chips{display:flex;gap:9px;overflow-x:auto;scrollbar-width:none;padding:2px 1px}
.chips::-webkit-scrollbar{display:none}
.chip{flex:0 0 auto;display:inline-flex;align-items:center;gap:7px;padding:8px 14px;border-radius:999px;
  border:1px solid var(--line-2);background:var(--surface);color:var(--ink);font-size:13.5px;cursor:pointer;
  transition:transform .18s,box-shadow .18s,background .18s,color .18s,border-color .18s;white-space:nowrap}
.chip:hover{transform:translateY(-1px);box-shadow:var(--shadow-sm)}
.chip .n{font-size:11.5px;color:var(--faint);font-variant-numeric:tabular-nums}
.chip[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:var(--bg);box-shadow:var(--shadow)}
.chip[aria-pressed="true"] .n{color:color-mix(in srgb,var(--bg) 62%,transparent)}

/* ---------- 卡片 ---------- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(322px,1fr));gap:26px;padding:30px 0 8px}
.card{position:relative;display:flex;flex-direction:column;background:var(--surface);
  border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow-sm);
  transition:transform .3s cubic-bezier(.2,.7,.3,1),box-shadow .3s,border-color .3s}
.card:hover{transform:translateY(-6px);box-shadow:var(--shadow-lg);border-color:var(--line-2)}
.card[hidden]{display:none !important}
.shot{position:relative;display:block;aspect-ratio:16/9;background:var(--surface-2);overflow:hidden}
.shot img{width:100%;height:100%;object-fit:cover;display:block;
  transform:scale(1.001);transition:transform .65s cubic-bezier(.2,.7,.3,1),filter .4s;filter:saturate(.94)}
.card:hover .shot img{transform:scale(1.055);filter:saturate(1.06)}
.shot::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(to top,rgba(8,8,10,.34),rgba(8,8,10,0) 42%)}
.num{position:absolute;left:12px;bottom:11px;z-index:2;font:640 11.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
  letter-spacing:.08em;color:#fff;opacity:.92;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.new{position:absolute;right:12px;top:12px;z-index:2;font-size:10.5px;font-weight:700;letter-spacing:.08em;
  padding:5px 8px;border-radius:7px;color:#fff;
  background:linear-gradient(120deg,var(--accent),var(--accent-2));box-shadow:0 4px 14px rgba(0,0,0,.25)}
.body{padding:16px 18px 17px;display:flex;flex-direction:column;gap:9px;flex:1}
.meta{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--faint);letter-spacing:.01em}
.meta .cat{display:inline-flex;align-items:center;gap:6px;color:var(--cat);font-weight:600}
.meta .cat::before{content:"";width:5px;height:5px;border-radius:50%;background:currentColor;box-shadow:0 0 0 3px color-mix(in srgb,currentColor 16%,transparent)}
.meta .dot{width:2px;height:2px;border-radius:50%;background:var(--faint);opacity:.7}
.card[data-cat="tech"]{--cat:var(--c-tech)}
.card[data-cat="method"]{--cat:var(--c-method)}
.card[data-cat="visual"]{--cat:var(--c-visual)}
.card[data-cat="music"]{--cat:var(--c-music)}
.card[data-cat="world"]{--cat:var(--c-world)}
.card[data-cat="shangmei"]{--cat:var(--c-shangmei)}
.card h3{margin:0;font-size:16.5px;line-height:1.42;letter-spacing:-.012em;font-weight:660}
.card h3 a{color:inherit;transition:color .18s}
.card:hover h3 a{color:var(--accent)}
.card .one{margin:0;font-size:13.4px;line-height:1.66;color:var(--muted);flex:1;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.links{display:flex;gap:8px;flex-wrap:wrap;margin-top:3px}
.links a{display:inline-flex;align-items:center;gap:5px;padding:5px 11px;border-radius:999px;
  border:1px solid var(--line-2);font-size:12.2px;color:var(--ink);transition:.18s}
.links a:hover{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.links a.primary{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.links a.primary:hover{background:linear-gradient(120deg,var(--accent),var(--accent-2));border-color:transparent;color:#fff}

/* 入场动画（无 JS 时自动显示） */
.js .card{opacity:0;transform:translateY(16px)}
.js .card.in{opacity:1;transform:none;
  transition:opacity .55s ease,transform .55s cubic-bezier(.2,.7,.3,1),box-shadow .3s,border-color .3s}

/* ---------- 空状态 ---------- */
.empty{display:none;text-align:center;padding:88px 20px 96px;color:var(--muted)}
.empty .ring{width:56px;height:56px;margin:0 auto 18px;border-radius:50%;border:1.5px dashed var(--line-2);
  display:grid;place-items:center;color:var(--faint);font-size:18px}
.empty b{display:block;color:var(--ink);font-size:16.5px;margin-bottom:7px;font-weight:640}
.empty span{font-size:13.5px}
body.is-empty .empty{display:block}
body.is-empty .grid{display:none}

/* ---------- 页脚 ---------- */
footer{margin-top:56px;padding:34px 0 64px;border-top:1px solid var(--line);color:var(--faint);font-size:12.5px}
.foot{display:flex;flex-wrap:wrap;gap:24px;justify-content:space-between;align-items:flex-start}
.foot p{margin:0;line-height:1.8;max-width:64ch}
.foot nav{display:flex;gap:16px;flex-wrap:wrap}
.foot a{color:var(--muted);border-bottom:1px solid transparent;transition:.18s}
.foot a:hover{color:var(--ink);border-bottom-color:var(--line-2)}
.foot .sign{margin-top:14px;font:600 10.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
  letter-spacing:.18em;text-transform:uppercase;color:var(--faint);opacity:.7}

/* ---------- 回到顶部 ---------- */
.totop{position:fixed;right:24px;bottom:24px;z-index:70;width:42px;height:42px;border-radius:50%;
  border:1px solid var(--line-2);background:color-mix(in srgb,var(--surface) 88%,transparent);
  backdrop-filter:blur(12px);color:var(--ink);cursor:pointer;display:grid;place-items:center;
  box-shadow:var(--shadow);opacity:0;transform:translateY(10px) scale(.94);pointer-events:none;transition:.28s}
.totop.show{opacity:1;transform:none;pointer-events:auto}
.totop:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.totop svg{width:16px;height:16px}

:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:6px}
@media (max-width:760px){
  .wrap{padding:0 18px}
  .hero{padding:34px 0 14px}
  .grid{grid-template-columns:1fr;gap:20px;padding-top:22px}
  .brand span{display:none}
  .search input{width:132px}
  .search input:focus{width:158px}
  .search kbd{display:none}
  .filters{top:57px}
  .stats li{padding:0 12px}
  .stats li:nth-child(4){display:none}
  .glow i{filter:blur(70px)}
  .totop{right:16px;bottom:16px}
  .foot{flex-direction:column}
}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *{transition:none !important;animation:none !important}
  .card:hover{transform:none}
  .js .card{opacity:1;transform:none}
}
</style>
</head>
<body>

<div class="glow" aria-hidden="true"><i></i><i></i><i></i></div>

<header class="top" id="top">
  <div class="wrap top-in">
    <a class="logo" href="./">
      <span class="mark" aria-hidden="true"></span>
      <span class="brand"><b>视频笔记</b><span>游戏开发 · AI 美术 · 声音与世界观</span></span>
    </a>
    <div class="top-spacer"></div>
    <div class="search">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.7-3.7"/></svg>
      <input id="q" type="search" placeholder="搜索标题、作者、一句话" autocomplete="off" aria-label="搜索视频笔记">
      <kbd>/</kbd>
    </div>
    <button class="icon-btn" id="theme" type="button" aria-label="切换深色 / 浅色主题" title="切换主题">
      <svg id="theme-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"></svg>
    </button>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <p class="eyebrow">Video Notes · 持续更新</p>
    <h1>把视频拆成<br><em>能回看的笔记</em></h1>
    <p class="lede">一条链接进来，出去的是<b>结构化摘要</b>、<b>带时间点的文字稿</b>和<b>去重后的关键帧</b>。数字、参数和图注都对着原片核过，随时能按时间点回到那一秒。</p>
    <ul class="stats">
      <li><b>{{N}}</b> 期</li>
      <li><b>{{NCAT}}</b> 个分类</li>
      <li><b>{{MINS}}</b> 分钟素材</li>
      <li><b>{{UPDATED}}</b> 更新</li>
      <li><a href="https://marshall-jimmy.github.io/video-notes/">在线阅读</a></li>
    </ul>
  </section>

  <div class="filters" id="filters">
    <div class="chips" role="group" aria-label="按分类筛选">
      <button class="chip" type="button" data-cat="all" aria-pressed="true">全部 <span class="n">{{N}}</span></button>
      {{CHIPS}}
    </div>
  </div>

  <section class="grid" id="grid" aria-label="视频列表">
    {{CARDS}}
  </section>

  <div class="empty" id="empty">
    <div class="ring">∅</div>
    <b>没有匹配的笔记</b>
    <span>换个关键词，或者点「全部」看完整列表。</span>
  </div>

  <footer>
    <div class="foot">
      <div>
        <p>摘要与关键帧由 AI 生成后人工校对。视频版权归原作者所有；除 11 期（随目录带原片，仅作学习引用）外，仓库只保留摘要、关键帧与引用。</p>
        <div class="sign">{{N}} EPISODES · {{UPDATED}}</div>
      </div>
      <nav>
        <a href="https://github.com/Marshall-Jimmy/video-notes/blob/main/AGENTS.md">交接说明</a>
        <a href="https://github.com/Marshall-Jimmy/video-notes/blob/main/README.md">目录说明</a>
        <a href="https://github.com/Marshall-Jimmy/video-notes">GitHub</a>
      </nav>
    </div>
  </footer>
</main>

<button class="totop" id="totop" type="button" aria-label="回到顶部">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
</button>

<script>
document.documentElement.classList.add('js');
(function(){
  var root = document.documentElement;
  var btn = document.getElementById('theme');
  var q = document.getElementById('q');
  var grid = document.getElementById('grid');
  var cards = [].slice.call(grid.querySelectorAll('.card'));
  var chips = [].slice.call(document.querySelectorAll('.chip'));
  var filters = document.getElementById('filters');
  var header = document.getElementById('top');
  var totop = document.getElementById('totop');
  var state = { cat: 'all', text: '' };

  /* ---------- 主题 ---------- */
  var saved = null;
  try { saved = localStorage.getItem('vidsum-theme'); } catch(e){}
  if (saved === 'dark' || saved === 'light') root.setAttribute('data-theme', saved);
  var SUN = '<circle cx="12" cy="12" r="4.1"/><path d="M12 2.8v2.1M12 19.1v2.1M2.8 12h2.1M19.1 12h2.1M5.4 5.4l1.5 1.5M17.1 17.1l1.5 1.5M18.6 5.4l-1.5 1.5M6.9 17.1l-1.5 1.5"/>';
  var MOON = '<path d="M20.4 14.7A8.5 8.5 0 1 1 9.3 3.6a6.9 6.9 0 0 0 11.1 11.1z"/>';
  function isDark(){
    var t = root.getAttribute('data-theme');
    if (t === 'dark') return true;
    if (t === 'light') return false;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function paint(){
    var dark = isDark();
    document.getElementById('theme-ico').innerHTML = dark ? MOON : SUN;
    btn.setAttribute('aria-label', dark ? '切换到浅色主题' : '切换到深色主题');
    var meta = document.querySelector('meta[name="theme-color"]:not([media])');
    if (meta) meta.setAttribute('content', dark ? '#08080a' : '#faf9f7');
  }
  paint();
  btn.addEventListener('click', function(){
    var next = isDark() ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('vidsum-theme', next); } catch(e){}
    paint();
    revealAll();
  });
  if (window.matchMedia){
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    (mq.addEventListener ? mq.addEventListener.bind(mq,'change') : mq.addListener.bind(mq))(paint);
  }

  /* ---------- 筛选 ---------- */
  function apply(){
    var kw = state.text.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function(c){
      var ok = (state.cat === 'all' || c.dataset.cat === state.cat) &&
               (!kw || c.dataset.search.indexOf(kw) !== -1);
      c.hidden = !ok;
      if (ok){ shown++; c.classList.add('in'); }
    });
    document.body.classList.toggle('is-empty', shown === 0);
    chips.forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.cat === state.cat ? 'true' : 'false'); });
  }
  chips.forEach(function(b){ b.addEventListener('click', function(){ state.cat = b.dataset.cat; apply(); }); });
  var t = 0;
  q.addEventListener('input', function(){
    clearTimeout(t);
    t = setTimeout(function(){ state.text = q.value; apply(); }, 80);
  });
  q.addEventListener('keydown', function(e){
    if (e.key === 'Escape'){ q.value = ''; state.text = ''; apply(); q.blur(); }
  });
  document.addEventListener('keydown', function(e){
    if (e.key === '/' && document.activeElement !== q && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)){
      e.preventDefault(); q.focus(); q.select();
    }
  });

  /* ---------- 入场动画 ---------- */
  function revealAll(){ cards.forEach(function(c){ c.classList.add('in'); }); }
  if ('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if (e.isIntersecting){
          var el = e.target;
          var idx = cards.indexOf(el) % 3;
          el.style.transitionDelay = (idx * 60) + 'ms';
          el.classList.add('in');
          io.unobserve(el);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: .06 });
    cards.forEach(function(c){ io.observe(c); });
    /* 兜底：若 2.5 秒后一个都没显示（老浏览器 / 观察器异常），全量显示 */
    setTimeout(function(){ if (!document.querySelector('.card.in')) revealAll(); }, 2500);
  } else {
    revealAll();
  }

  /* ---------- 滚动状态 ---------- */
  var ticking = false;
  function onScroll(){
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function(){
      var y = window.scrollY;
      header.classList.toggle('stuck', y > 8);
      filters.classList.toggle('stuck', y > 150);
      totop.classList.toggle('show', y > 720);
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  totop.addEventListener('click', function(){ window.scrollTo({ top: 0, behavior: 'smooth' }); });
})();
</script>
</body>
</html>
"""


CAT_LABEL = dict(CATS)


def card_html(it):
    d = it["dir"]
    esc = html.escape
    links = ['<a class="primary" href="%s/report.html">报告</a>' % esc(d, quote=True),
             '<a href="%s/summary.md">摘要</a>' % esc(d, quote=True),
             '<a href="%s/transcript.md">%s</a>' % (esc(d, quote=True), esc(it["kind"]))]
    for label, fn in it.get("extra", []):
        links.append('<a href="%s/%s">%s</a>' % (esc(d, quote=True), esc(fn, quote=True), esc(label)))
    cover = "%s/cover.jpg" % d
    hay = " ".join([it["title"], it["author"], it["one"], CAT_LABEL[it["cat"]], it["num"]]).lower()
    new = '<span class="new">NEW</span>' if it.get("is_new") else ""
    return f"""    <article class="card" data-cat="{it['cat']}" data-search="{esc(hay, quote=True)}">
      <a class="shot" href="{esc(d, quote=True)}/report.html" aria-label="{esc(it['title'], quote=True)}">
        <img src="{esc(cover, quote=True)}" alt="" loading="lazy" decoding="async" width="640" height="360">
        {new}
        <span class="num">{it['num']}</span>
      </a>
      <div class="body">
        <div class="meta">
          <span class="cat">{CAT_LABEL[it['cat']]}</span>
          <span class="dot"></span>
          <span>{esc(it['author'])}</span>
          <span class="dot"></span>
          <span>{esc(it['dur'])}</span>
        </div>
        <h3><a href="{esc(d, quote=True)}/report.html">{esc(it['title'])}</a></h3>
        <p class="one">{esc(it['one'])}</p>
        <div class="links">
          {"".join(links)}
        </div>
      </div>
    </article>"""


def total_minutes():
    secs = 0
    for it in DATA:
        mm, ss = it["dur"].split(":")
        secs += int(mm) * 60 + int(ss)
    return max(1, round(secs / 60))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)

    missing = []
    for it in DATA:
        for name in ("report.html", "summary.md", "transcript.md", "cover.jpg"):
            p = os.path.join(root, it["dir"], name)
            if not os.path.exists(p):
                missing.append(p)
    if missing:
        print("⚠️ 缺少文件：")
        for m in missing:
            print("   ", m)

    counts = {}
    for it in DATA:
        counts[it["cat"]] = counts.get(it["cat"], 0) + 1
    chips = []
    for key, label in CATS:
        if not counts.get(key):
            continue
        chips.append('<button class="chip" type="button" data-cat="%s" aria-pressed="false">%s '
                     '<span class="n">%d</span></button>' % (key, label, counts[key]))

    cards = "\n".join(card_html(it) for it in reversed(DATA))
    out = (TPL
           .replace("{{CARDS}}", cards)
           .replace("{{CHIPS}}", "\n      ".join(chips))
           .replace("{{MINS}}", str(total_minutes()))
           .replace("{{N}}", str(len(DATA)))
           .replace("{{NCAT}}", str(len(chips)))
           .replace("{{UPDATED}}", UPDATED))

    dest = os.path.join(root, "index.html")
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print(f"已生成 {dest}  （{len(DATA)} 期 / {len(chips)} 分类 / {len(out)//1024} KB）")


if __name__ == "__main__":
    main()
