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
         author="阿提笔记", dur="00:18", is_new=True,
         one="整片夜空用厚油彩笔触刷出来，笔触钉在树和山上随视差一起动；一盏提灯把人从雪松林牵到小屋门口，推门进室内。",
         dir="Fable_5.2_渲了片油彩极光，提着灯就能走进去_整片夜空都_7706862109681847552",
         kind="画面时间轴", extra=[("原片", "source.mp4")]),
    dict(num="12", cat="world", title="盘点八种朋克世界观",
         author="圆头图鉴", dur="03:45", is_new=True,
         one="赛博 / 蒸汽 / 废土 / 生物 / 柴油 / 原子 / 发条 / 阳光，八种都是「一个历史时代 + 一项被推到极致的技术 + 一个治不好的矛盾」。",
         dir="盘点八种朋克世界观_盘点八种朋克世界观_盘点_科普_朋克世界观_7713549614804258074",
         kind="口播稿"),
]

TPL = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>视频笔记 · 游戏开发 / AI 美术 / 声音与世界观</title>
<meta name="description" content="把视频抓成结构化摘要 + 带时间点文字稿 + 关键帧截图，持续更新。">
<style>
:root{
  --bg:#fbfbfd; --bg-soft:#f2f2f5; --card:#ffffff; --text:#1d1d1f; --muted:#6e6e73;
  --line:rgba(0,0,0,.09); --line-strong:rgba(0,0,0,.16);
  --accent:#0071e3; --accent-soft:rgba(0,113,227,.10);
  --shadow:0 1px 2px rgba(0,0,0,.04),0 8px 24px rgba(0,0,0,.06);
  --shadow-hover:0 2px 6px rgba(0,0,0,.06),0 18px 44px rgba(0,0,0,.13);
  --radius:18px;
  --c-tech:#0b6bcb; --c-method:#7b4bd8; --c-visual:#0f9d84; --c-music:#c47a00; --c-world:#d1426e;
}
html[data-theme="dark"]{
  --bg:#0b0b0d; --bg-soft:#141417; --card:#15151a; --text:#f5f5f7; --muted:#a1a1a6;
  --line:rgba(255,255,255,.10); --line-strong:rgba(255,255,255,.18);
  --accent:#2997ff; --accent-soft:rgba(41,151,255,.16);
  --shadow:0 1px 2px rgba(0,0,0,.5),0 10px 30px rgba(0,0,0,.45);
  --shadow-hover:0 2px 8px rgba(0,0,0,.6),0 22px 50px rgba(0,0,0,.6);
  --c-tech:#5ab0ff; --c-method:#b18bff; --c-visual:#4fd6bb; --c-music:#f0b74d; --c-world:#ff7fa1;
}
@media (prefers-color-scheme: dark){
  html[data-theme="auto"]{
    --bg:#0b0b0d; --bg-soft:#141417; --card:#15151a; --text:#f5f5f7; --muted:#a1a1a6;
    --line:rgba(255,255,255,.10); --line-strong:rgba(255,255,255,.18);
    --accent:#2997ff; --accent-soft:rgba(41,151,255,.16);
    --shadow:0 1px 2px rgba(0,0,0,.5),0 10px 30px rgba(0,0,0,.45);
    --shadow-hover:0 2px 8px rgba(0,0,0,.6),0 22px 50px rgba(0,0,0,.6);
    --c-tech:#5ab0ff; --c-method:#b18bff; --c-visual:#4fd6bb; --c-music:#f0b74d; --c-world:#ff7fa1;
  }
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--bg); color:var(--text);
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro SC","SF Pro Text","PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif;
  font-size:16px; line-height:1.6; -webkit-font-smoothing:antialiased;
  transition:background .25s ease,color .25s ease;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}

/* ---------- 顶栏 ---------- */
header.top{
  position:sticky;top:0;z-index:50;
  backdrop-filter:saturate(180%) blur(20px); -webkit-backdrop-filter:saturate(180%) blur(20px);
  background:color-mix(in srgb, var(--bg) 82%, transparent);
  border-bottom:1px solid var(--line);
}
.top-in{display:flex;align-items:center;gap:18px;padding:12px 0}
.brand{display:flex;flex-direction:column;line-height:1.25;min-width:0}
.brand b{font-size:17px;letter-spacing:.01em;font-weight:650}
.brand span{font-size:12.5px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.top-spacer{flex:1}
.search{position:relative;flex:0 0 auto}
.search input{
  width:280px;max-width:42vw;padding:9px 34px 9px 36px;
  border:1px solid var(--line-strong);border-radius:999px;background:var(--bg-soft);
  color:var(--text);font-size:14px;outline:none;transition:.2s;
}
.search input::placeholder{color:var(--muted)}
.search input:focus{border-color:var(--accent);background:var(--card);box-shadow:0 0 0 4px var(--accent-soft)}
.search .ico{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:15px;height:15px;opacity:.5;pointer-events:none}
.search kbd{
  position:absolute;right:10px;top:50%;transform:translateY(-50%);
  font:600 11px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--muted);
  border:1px solid var(--line-strong);border-bottom-width:2px;border-radius:5px;padding:3px 5px;pointer-events:none;
}
.search input:focus + kbd{opacity:0}
.icon-btn{
  display:grid;place-items:center;width:38px;height:38px;flex:0 0 auto;
  border:1px solid var(--line-strong);border-radius:50%;background:var(--bg-soft);
  color:var(--text);cursor:pointer;transition:.2s;
}
.icon-btn:hover{background:var(--card);box-shadow:var(--shadow)}
.icon-btn svg{width:17px;height:17px}

/* ---------- 概览 ---------- */
.hero{padding:44px 0 10px}
.hero h1{margin:0 0 10px;font-size:clamp(26px,4.2vw,40px);line-height:1.18;letter-spacing:-.02em;font-weight:700}
.hero p{margin:0;color:var(--muted);font-size:15px;max-width:62ch}
.counts{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;color:var(--muted)}
.counts b{color:var(--text);font-weight:650}

/* ---------- 筛选 ---------- */
.filters{position:sticky;top:63px;z-index:40;padding:14px 0 12px;
  background:color-mix(in srgb, var(--bg) 88%, transparent);
  backdrop-filter:saturate(180%) blur(14px);-webkit-backdrop-filter:saturate(180%) blur(14px);
  border-bottom:1px solid transparent;transition:border-color .2s}
.filters.stuck{border-bottom-color:var(--line)}
.chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
.chips::-webkit-scrollbar{display:none}
.chip{
  flex:0 0 auto;display:inline-flex;align-items:center;gap:7px;
  padding:7px 13px;border-radius:999px;border:1px solid var(--line-strong);
  background:var(--bg-soft);color:var(--text);font-size:13.5px;cursor:pointer;
  transition:.18s;white-space:nowrap;
}
.chip:hover{background:var(--card);box-shadow:var(--shadow)}
.chip .n{font-size:11.5px;color:var(--muted);font-variant-numeric:tabular-nums}
.chip[aria-pressed="true"]{background:var(--text);color:var(--bg);border-color:var(--text)}
.chip[aria-pressed="true"] .n{color:color-mix(in srgb, var(--bg) 70%, transparent)}

/* ---------- 卡片 ---------- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:22px;padding:26px 0 10px}
.card{
  position:relative;display:flex;flex-direction:column;
  background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
  overflow:hidden;box-shadow:var(--shadow);
  transition:transform .22s cubic-bezier(.2,.7,.3,1),box-shadow .22s,border-color .22s;
}
.card:hover{transform:translateY(-4px);box-shadow:var(--shadow-hover);border-color:var(--line-strong)}
.card .shot{position:relative;display:block;aspect-ratio:16/9;background:var(--bg-soft);overflow:hidden}
.card .shot img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s cubic-bezier(.2,.7,.3,1)}
.card:hover .shot img{transform:scale(1.045)}
.card .num{
  position:absolute;left:12px;top:12px;z-index:2;
  font:650 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.06em;
  padding:6px 9px;border-radius:8px;color:#fff;
  background:rgba(0,0,0,.55);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
}
.card .cat{
  position:absolute;right:12px;top:12px;z-index:2;font-size:11.5px;font-weight:600;
  padding:5px 9px;border-radius:8px;color:#fff;
  background:var(--tag,rgba(0,0,0,.55));backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);
}
.card[data-cat="tech"]{--tag:var(--c-tech)}
.card[data-cat="method"]{--tag:var(--c-method)}
.card[data-cat="visual"]{--tag:var(--c-visual)}
.card[data-cat="music"]{--tag:var(--c-music)}
.card[data-cat="world"]{--tag:var(--c-world)}
.card .new{
  position:absolute;left:12px;bottom:12px;z-index:2;font-size:11px;font-weight:650;letter-spacing:.04em;
  padding:4px 8px;border-radius:7px;color:#fff;background:#e0355f;
}
.card .body{padding:15px 17px 16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{margin:0;font-size:16.5px;line-height:1.38;letter-spacing:-.01em;font-weight:650}
.card h3 a{color:inherit}
.card h3 a:hover{color:var(--accent);text-decoration:none}
.card .by{font-size:12.5px;color:var(--muted);display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.card .by .dot{width:3px;height:3px;border-radius:50%;background:var(--muted);opacity:.6}
.card .one{margin:0;font-size:13.5px;color:color-mix(in srgb, var(--text) 78%, transparent);line-height:1.62;flex:1}
.card .links{display:flex;gap:8px;flex-wrap:wrap;margin-top:2px}
.card .links a{
  display:inline-flex;align-items:center;gap:5px;
  padding:5px 11px;border-radius:999px;border:1px solid var(--line-strong);
  font-size:12.5px;color:var(--text);background:transparent;transition:.16s;
}
.card .links a:hover{background:var(--accent-soft);border-color:var(--accent);color:var(--accent);text-decoration:none}
.card .links a.primary{background:var(--text);color:var(--bg);border-color:var(--text)}
.card .links a.primary:hover{background:var(--accent);border-color:var(--accent);color:#fff}

.empty{display:none;text-align:center;padding:72px 20px;color:var(--muted)}
.empty b{display:block;color:var(--text);font-size:17px;margin-bottom:8px}
.card[hidden]{display:none !important}
body.is-filtered .empty{display:block}

/* ---------- 页脚 ---------- */
footer{margin-top:34px;padding:26px 0 56px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}
footer p{margin:0 0 8px}
footer a{color:var(--muted);text-decoration:underline;text-underline-offset:2px}
footer a:hover{color:var(--accent)}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:4px}
@media (max-width:720px){
  .wrap{padding:0 16px}
  .hero{padding:30px 0 6px}
  .grid{grid-template-columns:1fr;gap:18px;padding-top:20px}
  .search input{width:160px}
  .search kbd{display:none}
  .brand span{display:none}
  .filters{top:59px}
}
@media (prefers-reduced-motion: reduce){
  *{transition:none !important;animation:none !important}
  .card:hover{transform:none}
}
</style>
</head>
<body>

<header class="top">
  <div class="wrap top-in">
    <div class="brand">
      <b>视频笔记</b>
      <span>游戏开发 · AI 美术 · 声音与世界观</span>
    </div>
    <div class="top-spacer"></div>
    <div class="search">
      <svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
      <input id="q" type="search" placeholder="搜标题、作者、一句话" autocomplete="off" aria-label="搜索视频笔记">
      <kbd>/</kbd>
    </div>
    <button class="icon-btn" id="theme" type="button" aria-label="切换深色 / 浅色主题" title="切换主题">
      <svg id="theme-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M18.7 5.3l-1.6 1.6M6.9 17.1l-1.6 1.6"/></svg>
    </button>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <h1>把视频拆成能回看的笔记</h1>
    <p>一条链接进来，出去的是<b>结构化摘要</b>、<b>带时间点的文字稿</b>和<b>去重后的关键帧</b>。数字和图注都对着原片核过。</p>
    <div class="counts">
      <span><b>{{N}}</b> 期</span>
      <span><b>{{NCAT}}</b> 个分类</span>
      <span>最近更新 <b>{{UPDATED}}</b></span>
      <span>在线阅读 <a href="https://marshall-jimmy.github.io/video-notes/">marshall-jimmy.github.io/video-notes</a></span>
    </div>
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
    <b>没有匹配的笔记</b>
    换个关键词试试，或者点「全部」看完整列表。
  </div>

  <footer>
    <p>摘要与关键帧由 AI 生成后人工校对。视频版权归原作者所有；除 11 期（随目录带原片，仅作学习引用）外，仓库只保留摘要、关键帧与引用。</p>
    <p>流程与交接说明见 <a href="https://github.com/Marshall-Jimmy/video-notes/blob/main/AGENTS.md">AGENTS.md</a>，目录说明见 <a href="https://github.com/Marshall-Jimmy/video-notes/blob/main/README.md">README.md</a>。</p>
  </footer>
</main>

<script>
(function(){
  var root = document.documentElement;
  var btn = document.getElementById('theme');
  var q = document.getElementById('q');
  var grid = document.getElementById('grid');
  var cards = [].slice.call(grid.querySelectorAll('.card'));
  var chips = [].slice.call(document.querySelectorAll('.chip'));
  var filters = document.getElementById('filters');
  var state = { cat: 'all', text: '' };

  /* ---------- 主题 ---------- */
  var saved = null;
  try { saved = localStorage.getItem('vidsum-theme'); } catch(e){}
  if (saved === 'dark' || saved === 'light') root.setAttribute('data-theme', saved);
  function isDark(){
    var t = root.getAttribute('data-theme');
    if (t === 'dark') return true;
    if (t === 'light') return false;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function paintIcon(){
    var dark = isDark();
    document.getElementById('theme-ico').innerHTML = dark
      ? '<path d="M20.5 14.6A8.6 8.6 0 1 1 9.4 3.5a7 7 0 0 0 11.1 11.1z"/>'
      : '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M18.7 5.3l-1.6 1.6M6.9 17.1l-1.6 1.6"/>';
    btn.setAttribute('aria-label', dark ? '切换到浅色主题' : '切换到深色主题');
  }
  paintIcon();
  btn.addEventListener('click', function(){
    var next = isDark() ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('vidsum-theme', next); } catch(e){}
    paintIcon();
  });
  if (window.matchMedia){
    var mq = window.matchMedia('(prefers-color-scheme: dark)');
    (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(paintIcon);
  }

  /* ---------- 筛选 ---------- */
  function apply(){
    var kw = state.text.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function(c){
      var okCat = state.cat === 'all' || c.dataset.cat === state.cat;
      var hay = c.dataset.search;
      var okText = !kw || hay.indexOf(kw) !== -1;
      var ok = okCat && okText;
      c.hidden = !ok;
      if (ok) shown++;
    });
    document.body.classList.toggle('is-filtered', shown === 0);
    chips.forEach(function(b){
      b.setAttribute('aria-pressed', b.dataset.cat === state.cat ? 'true' : 'false');
    });
  }
  chips.forEach(function(b){
    b.addEventListener('click', function(){ state.cat = b.dataset.cat; apply(); });
  });
  var t = 0;
  q.addEventListener('input', function(){
    clearTimeout(t);
    t = setTimeout(function(){ state.text = q.value; apply(); }, 90);
  });
  q.addEventListener('keydown', function(e){
    if (e.key === 'Escape'){ q.value = ''; state.text = ''; apply(); q.blur(); }
  });
  document.addEventListener('keydown', function(e){
    if (e.key === '/' && document.activeElement !== q){ e.preventDefault(); q.focus(); q.select(); }
  });

  /* ---------- 滚动时给筛选条补分隔线 ---------- */
  var hero = document.querySelector('.hero');
  function onScroll(){
    filters.classList.toggle('stuck', window.scrollY > (hero ? hero.offsetTop + hero.offsetHeight - 80 : 120));
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
</script>
</body>
</html>
"""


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
        <span class="num">{it['num']}</span>
        <span class="cat">{CAT_LABEL[it['cat']]}</span>
        {new}
      </a>
      <div class="body">
        <h3><a href="{esc(d, quote=True)}/report.html">{esc(it['title'])}</a></h3>
        <div class="by"><span>{esc(it['author'])}</span><span class="dot"></span><span>{esc(it['dur'])}</span></div>
        <p class="one">{esc(it['one'])}</p>
        <div class="links">
          {"".join(links)}
        </div>
      </div>
    </article>"""


CAT_LABEL = dict(CATS)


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

    cards = "\n".join(card_html(it) for it in DATA)
    html_out = (TPL
                .replace("{{CARDS}}", cards)
                .replace("{{CHIPS}}", "\n      ".join(chips))
                .replace("{{N}}", str(len(DATA)))
                .replace("{{NCAT}}", str(len(chips)))
                .replace("{{UPDATED}}", UPDATED))

    dest = os.path.join(root, "index.html")
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(html_out)
    print(f"已生成 {dest}  （{len(DATA)} 期 / {len(chips)} 个分类 / {len(html_out)//1024} KB）")


if __name__ == "__main__":
    main()
