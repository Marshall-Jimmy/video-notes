#!/usr/bin/env python
"""列出某个抖音账号的全部作品（个人主页链接 → 结构化列表）。

用法:
    python tools/fetch_profile.py "https://v.douyin.com/xxxx/"        # 短链/主页链接都行
    python tools/fetch_profile.py MS4wLjABAAAA... --out .posts.json

为什么要单独一个脚本：`vidsum.py prepare` 只吃单条视频，而「查看TA的更多作品」给的是
`share/user/...` 主页链接。这里用有头浏览器拦 `aweme/v1/web/aweme/post/`，滚到底拿全量，
输出的 JSON 里含 `video.play_addr`（无水印直链）、`statistics`、`desc`，可直接喂给
`tools/batch_prepare.py`。

⚠️ 少数账号开了「仅登录可见」，接口会返回空列表（`not_login_module`）。脚本会明确报出来，
   这不是抓取方式的问题——同机器上别的账号仍能拿到全量。
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def resolve(url: str) -> str:
    """短链 → 最终 URL（拿 sec_uid）。"""
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.geturl()
    except Exception:
        return url


def sec_uid_of(url: str) -> str:
    import re
    m = re.search(r"sec_uid=([A-Za-z0-9_\-]+)", url)
    if m:
        return m.group(1)
    m = re.search(r"/user/([A-Za-z0-9_\-]+)", url)
    if m:
        return m.group(1)
    raise SystemExit(f"URL 里找不到 sec_uid: {url}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default=".posts.json")
    ap.add_argument("--scroll", type=int, default=14, help="向下滚动次数")
    args = ap.parse_args()

    final = resolve(args.url)
    sec = sec_uid_of(final)
    home = f"https://www.douyin.com/user/{sec}"
    print("sec_uid:", sec)

    from playwright.sync_api import sync_playwright
    posts = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", headless=False,
                              args=["--window-position=-3000,-3000", "--mute-audio"])
        ctx = b.new_context(user_agent=UA, viewport={"width": 1440, "height": 900}, locale="zh-CN")
        pg = ctx.new_page()

        state = {"gated": False}

        def on_resp(r):
            if "/aweme/v1/web/aweme/post/" in r.url:
                try:
                    d = r.json()
                except Exception:
                    return
                posts.extend(d.get("aweme_list") or [])
                if d.get("not_login_module") or (not d.get("aweme_list") and d.get("has_more") == 0):
                    state["gated"] = True

        pg.on("response", on_resp)
        pg.goto(home, timeout=90000, wait_until="domcontentloaded")
        pg.wait_for_timeout(8000)
        print("nickname:", pg.evaluate(
            "()=>{const e=document.querySelector('h1');return e?e.textContent.trim():''}"))
        for _ in range(args.scroll):
            pg.mouse.wheel(0, 2400)
            pg.wait_for_timeout(2200)
        b.close()

    seen, uniq = set(), []
    for a in posts:
        if a["aweme_id"] in seen:
            continue
        seen.add(a["aweme_id"])
        uniq.append(a)

    payload = {"sec_uid": sec, "home": home, "count": len(uniq), "items": uniq}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
    print(f"共 {len(uniq)} 条 → {args.out}\n")
    for a in uniq:
        v = a.get("video") or {}
        print(f"  {a['aweme_id']}  {v.get('duration', 0)/1000:6.1f}s  {v.get('width')}x{v.get('height')}  "
              f"{(a.get('desc') or '').splitlines()[0][:60]}")

    if not uniq:
        print("\n⚠️  这个账号的作品列表拿不到。多半是**账号级限制**：作者开了「仅登录可见」，"
              "接口会返回 aweme_list: [] + not_login_module（页面上只显示「看更多最新作品 → 登录」）。\n"
              "   不是脚本坏了——同一台机器上别的账号仍能正常拉到全量。\n"
              "   可行路径：① 用已登录的浏览器会话（扫码登录一次，登录态存独立 profile 目录）；\n"
              "            ② 让用户逐条贴作品分享链接，按单条视频处理（`vidsum.py prepare` 不受此限制）。")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
