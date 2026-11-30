"""整账号批处理第一步：从 .posts.json 批量下载 → 抽帧 → 导音轨 → 写 manifest。

复用 skill 的 keyframes.py / vidsum.split_audio，不另写一套算法。

用法:
    python tools/batch_prepare.py .posts_new.json --ids id1,id2 --max-frames 10
    python tools/batch_prepare.py .posts_new.json --ids @todo.txt
    python tools/batch_prepare.py .posts_new.json --skip-existing
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
import urllib.request

SKILL = os.path.expanduser("~/.workbuddy/skills/video-summarize/scripts")
sys.path.insert(0, SKILL)

import keyframes as K  # noqa: E402
import vidsum as V  # noqa: E402
from common import fmt_ts, human_size, probe_duration, probe_streams, slugify  # noqa: E402

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")


def pick_url(item):
    """优先高码率源，退回落 play_addr。"""
    v = item.get("video") or {}
    best, best_br = None, -1
    for br in v.get("bit_rate") or []:
        url = ((br.get("play_addr") or {}).get("url_list") or [None])[0]
        if not url:
            continue
        rate = br.get("bit_rate") or 0
        if rate > best_br:
            best, best_br = url, rate
    if best:
        return best
    return ((v.get("play_addr") or {}).get("url_list") or [None])[0]


def download(url, dest, log=print):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": "https://www.douyin.com/",
        "Accept": "*/*",
    })
    tmp = dest + ".part"
    with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0)
        got = 0
        while True:
            buf = r.read(1 << 20)
            if not buf:
                break
            f.write(buf)
            got += len(buf)
    os.replace(tmp, dest)
    log(f"      下载 {human_size(got)}" + (f" / {human_size(total)}" if total else ""))


def one(item, root, max_frames, log=print):
    aid = item["aweme_id"]
    desc = (item.get("desc") or "").strip()
    slug = slugify(desc.split("\n")[0] or desc or "video", 32)
    workdir = os.path.join(root, f"{slug}_{aid}")
    mpath = os.path.join(workdir, "manifest.json")
    if os.path.isfile(mpath) and item.get("_skip", False):
        log(f"  跳过（已存在）：{os.path.basename(workdir)}")
        return mpath
    os.makedirs(workdir, exist_ok=True)

    video = os.path.join(workdir, "source.mp4")
    if not (os.path.isfile(video) and os.path.getsize(video) > 100_000):
        url = pick_url(item)
        if not url:
            raise RuntimeError("没有可下载地址")
        download(url, video, log)

    dur = probe_duration(video) or (item.get("duration") or 0) / 1000.0
    st = probe_streams(video)
    w = h = None
    fps = None
    for s in st.get("streams", []):
        if s.get("codec_type") == "video":
            w, h, fps = s.get("width"), s.get("height"), s.get("r_frame_rate")
            break
    log(f"      {fmt_ts(dur)}  {w}x{h}  {human_size(os.path.getsize(video))}")

    stats = item.get("statistics") or {}
    music = ((item.get("music") or {}).get("title") or "")
    meta = {
        "id": aid,
        "url": f"https://www.douyin.com/video/{aid}",
        "platform": "抖音",
        "kind": "video",
        "title": desc.split("\n")[0],
        "description": desc,
        "author": (item.get("author") or {}).get("nickname"),
        "music": music,
        "stats": {
            "digg": stats.get("digg_count"),
            "collect": stats.get("collect_count"),
            "comment": stats.get("comment_count"),
            "share": stats.get("share_count"),
        },
        "create_time": item.get("create_time"),
        "duration": round(dur, 2),
        "duration_h": fmt_ts(dur),
        "bytes": os.path.getsize(video),
        "width": w, "height": h, "fps": fps,
        "file": video,
        "workdir": workdir,
    }
    json.dump(meta, open(os.path.join(workdir, "meta.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    log("      抽帧")
    # 采样缓存放系统临时目录：workspace 里批量删文件会被安全策略拦下
    cand_root = tempfile.mkdtemp(prefix="vidsum_cand_")
    cands = K.extract_candidates(video, cand_root, dur, log)
    chosen = K.pick(cands, dur, max_frames, 2.0)
    pairs = K.export(video, chosen, os.path.join(workdir, "frames"))
    frames = [{"idx": i, "t": round(r["t"], 2), "ts": fmt_ts(r["t"]), "file": r["file"]}
              for i, (r, _) in enumerate(zip(chosen, pairs), 1)]
    sheet = K.contact_sheet(pairs, os.path.join(workdir, "contact_sheet.jpg"))

    chunks = V.split_audio(video, workdir, dur, 0.0, log)

    manifest = {
        "url": meta["url"], "platform": "抖音", "kind": "video",
        "title": meta["title"], "author": meta["author"],
        "description": desc, "music": music, "stats": meta["stats"],
        "duration": meta["duration"], "duration_h": meta["duration_h"],
        "size": f"{w}x{h}" if w else "", "video": video, "workdir": workdir,
        "frames": frames, "contact_sheet": sheet, "audio_chunks": chunks,
        "transcript": None,
    }
    json.dump(manifest, open(mpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return mpath


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts")
    ap.add_argument("--ids", default="", help="逗号分隔，或 @文件（每行一个 id）")
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--max-frames", type=int, default=10)
    ap.add_argument("--root", default=".")
    a = ap.parse_args()

    data = json.load(open(a.posts, encoding="utf-8"))
    items = data["items"] if isinstance(data, dict) else data
    spec = a.ids
    if spec.startswith("@"):
        ids = [l.strip() for l in open(spec[1:], encoding="utf-8") if l.strip() and not l.startswith("#")]
    elif spec:
        ids = [x.strip() for x in spec.split(",") if x.strip()]
    else:
        ids = [it["aweme_id"] for it in items]
    by = {it["aweme_id"]: it for it in items}
    root = os.path.abspath(a.root)

    done, fail = [], []
    for aid in ids:
        it = by.get(aid)
        if not it:
            print(f"!! 找不到 {aid}")
            fail.append(aid)
            continue
        it["_skip"] = a.skip_existing
        print(f"\n[{len(done)+len(fail)+1}/{len(ids)}] {aid}  {(it.get('desc') or '')[:36]}")
        try:
            done.append(one(it, root, a.max_frames))
        except Exception as e:  # noqa: BLE001
            print(f"   失败：{e}")
            fail.append(aid)
    print(f"\n完成 {len(done)} 失败 {len(fail)}")
    if fail:
        print("失败：" + ",".join(fail))
    for p in done:
        print(p)


if __name__ == "__main__":
    main()
