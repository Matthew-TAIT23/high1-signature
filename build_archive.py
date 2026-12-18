#!/usr/bin/env python3
"""
하이원 시그니처 미디어 공연 사이트 - 폴더를 읽어 사이트 데이터를 만드는 스크립트

폴더 규칙 (자세한 내용은 README.md)
  site.txt                   사이트 이름, 시즌, 소개, 키비주얼, 공연장·위치, 공연시간, 문의처, SNS 주소
  keyvisual.jpg              메인 히어로 키비주얼
  works/1_세레나의 모험/     작품 1편 = 폴더 1개 (앞 숫자 = 표시 순서)
      info.txt               제목, 시즌, 소개(한 줄), 영상(유튜브 주소), 장소
      thumb.jpg              (선택) 썸네일. 없으면 유튜브 썸네일을 자동으로 받아 씀
      info.jpg               (선택) 공연소개에 쓰는 공연 정보 이미지 (4:3)
      video.mp4              (선택) 영상 파일. 유튜브라면 info.txt 의 '영상:' 에 주소
      photos/                시즌 공연 현장 사진
      cardnews/              카드뉴스 (01.jpg, 02.jpg … 순서대로)
  photos/                    작품을 나누지 않은 공연 현장 사진 (사이트의 '현장 사진')
  phototime/                 포토타임 사진
  promo/1_대표 영상/          공연 홍보영상 1편 = 폴더 1개 (info.txt 의 제목·영상, thumb.jpg, video.mp4)
  making/1_2026 하반기/      메이킹 필름 1편 = 폴더 1개 (info.txt 의 제목·시즌·설명, poster.jpg, video.mp4)
                             making/ 바로 아래에 파일을 두면 예전처럼 1편으로 읽음

실행
  python3 tools/build_archive.py                  # 사이트 폴더 안에서
  python3 tools/build_archive.py /volume1/web/signature

이미 만든 썸네일은 건너뛰므로 자주 실행해도 됩니다.
"""
import json, re, sys, hashlib, urllib.request
from datetime import datetime
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow가 필요합니다:  python3 -m pip install pillow")

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
IMG = {".jpg", ".jpeg", ".png", ".webp"}
VID = {".mp4", ".webm"}
THUMB, LARGE = 800, 2400
KEYS = ("제목", "시즌", "날짜", "길이", "작품", "구분", "표지글", "소개", "영상", "장소", "설명", "장면", "기간", "시간", "러닝타임", "사이트명", "키비주얼", "공연장",
        "주소", "공연시간", "이메일", "전화", "지도검색어", "원본받기",
        "상세위치", "운영기간", "관람료", "문의부서", "인스타그램", "유튜브", "페이스북", "블로그", "홈페이지")


def read_kv(path: Path) -> dict:
    out, key = {"장면": [], "시간": []}, None
    if not path.exists():
        return out
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"^\s*([^:：]{1,8})\s*[:：]\s*(.*)$", raw)
        if m and m.group(1).strip() in KEYS:
            key, val = m.group(1).strip(), m.group(2).strip()
            if key == "장면":
                t = re.match(r"^(\d{1,2}):(\d{2})\s+(.+)$", val)
                if t:
                    out["장면"].append({"t": int(t.group(1)) * 60 + int(t.group(2)), "label": t.group(3)})
                elif "|" in val:
                    a, b = val.split("|", 1)
                    out["장면"].append({"t": None, "label": a.strip(), "text": b.strip()})
                else:
                    out["장면"].append({"t": None, "label": val})
                key = None
            elif key == "시간":
                a, b = val.split("|", 1) if "|" in val else ("매일", val)
                out["시간"].append({"days": a.strip(), "time": b.strip()})
                key = None
            else:
                out[key] = val
        elif key == "설명" and raw.strip():
            out["설명"] = (out.get("설명", "") + "\n" + raw.strip()).strip()
    return out


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def resized(src: Path, kind: str, size: int):
    key = hashlib.md5(rel(src).encode()).hexdigest()[:12]
    dst = ROOT / kind / f"{key}.jpg"
    if not (dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime):
        dst.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((size, size), Image.LANCZOS)
            im.save(dst, "JPEG", quality=85, progressive=True)
    with Image.open(dst) as im:
        return rel(dst), im.size


def image(src: Path, keep_original=True, **extra):
    t, (w, h) = resized(src, "thumbs", THUMB)
    l, _ = resized(src, "web", LARGE)
    d = {"thumb": t, "src": l, "w": w, "h": h, "name": src.name, **extra}
    if keep_original:
        d["original"] = rel(src)
    return d


def files(folder: Path, exts):
    if not folder.exists():
        return []
    return sorted((p for p in folder.iterdir() if p.suffix.lower() in exts and not p.name.startswith(".")),
                  key=lambda p: p.name)


def youtube_id(url: str):
    m = re.search(r"(?:youtu\.be/|v=|embed/|shorts/)([\w-]{11})", url or "")
    return m.group(1) if m else None


def video_of(folder: Path, info: dict):
    yt = youtube_id(info.get("영상", ""))
    if yt:
        return {"type": "youtube", "id": yt}
    v = files(folder, VID)
    return {"type": "file", "src": rel(v[0])} if v else None


def mp4_length(path: Path) -> str:
    """mp4 파일 안의 길이 정보(mvhd)를 읽어 '05:12' 형태로 돌려줌. 못 읽으면 빈 문자열."""
    try:
        size = path.stat().st_size
        with path.open("rb") as f:
            chunks = [f.read(4 * 1024 * 1024)]
            if size > 4 * 1024 * 1024:
                f.seek(max(0, size - 8 * 1024 * 1024))
                chunks.append(f.read())
        for data in chunks:
            i = data.find(b"mvhd")
            if i < 0:
                continue
            ver = data[i + 4]
            if ver == 1:
                ts = int.from_bytes(data[i + 24:i + 28], "big"); du = int.from_bytes(data[i + 28:i + 36], "big")
            else:
                ts = int.from_bytes(data[i + 16:i + 20], "big"); du = int.from_bytes(data[i + 20:i + 24], "big")
            if ts:
                sec = round(du / ts)
                return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60:02d}:{sec % 60:02d}"
    except Exception:
        pass
    return ""


def file_date(path: Path) -> str:
    try:
        return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d")
    except Exception:
        return ""


def video_meta(folder: Path, info: dict, video):
    """날짜·길이: info.txt 에 적힌 값이 먼저, 없으면 영상 파일에서 자동으로 채움."""
    date, length = info.get("날짜", ""), info.get("길이", "")
    src = ROOT / video["src"] if video and video.get("type") == "file" else None
    if src and src.exists():
        date = date or file_date(src)
        length = length or mp4_length(src)
    if not date:
        imgs = files(folder, IMG)
        date = file_date(imgs[0]) if imgs else ""
    return date, length


def youtube_thumb(vid: str):
    """유튜브 썸네일을 받아 thumbs/ 에 저장. 서버에서 인터넷이 안 되면 유튜브 주소를 그대로 씀."""
    dst = ROOT / "thumbs" / f"yt_{vid}.jpg"
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        for q in ("maxresdefault", "sddefault", "hqdefault"):
            try:
                with urllib.request.urlopen(f"https://i.ytimg.com/vi/{vid}/{q}.jpg", timeout=10) as r:
                    data = r.read()
                if len(data) > 5000:
                    dst.write_bytes(data)
                    break
            except Exception:
                continue
    if dst.exists():
        return image(dst, keep_original=False)
    url = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    return {"thumb": url, "src": url, "w": 480, "h": 360, "name": "youtube"}


def cover_of(folder: Path, video=None):
    for p in files(folder, IMG):
        if p.stem.lower() in ("thumb", "poster", "썸네일", "포스터", "대표"):
            return image(p, keep_original=False)
    if video and video.get("type") == "youtube":
        return youtube_thumb(video["id"])
    ph = files(folder / "photos", IMG)
    return image(ph[0], keep_original=False) if ph else None


def natural(p: Path):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p.name)]


def build_works():
    works, base = [], ROOT / "works"
    if not base.exists():
        return works
    for folder in sorted(base.iterdir(), key=natural):
        if not folder.is_dir() or folder.name.startswith((".", "@", "#")):
            continue
        m = re.match(r"^(\d+)[_ .-]+(.+)$", folder.name)
        info = read_kv(folder / "info.txt")
        wid = f"w-{int(m.group(1))}" if m else "w-" + hashlib.md5(folder.name.encode()).hexdigest()[:6]
        title = info.get("제목") or (m.group(2) if m else folder.name)
        video = video_of(folder, info)
        w = {
            "id": wid, "title": title, "season": info.get("시즌", ""),
            "line": info.get("소개", ""), "venue": info.get("장소", ""), "desc": info.get("설명", ""),
            "period": info.get("기간", ""), "times": info["시간"],
            "scenes": [dict(sc, img=(image(im, keep_original=False) if im else None))
                       for sc, im in zip(info["장면"], files(folder / "scenes", IMG) + [None] * len(info["장면"]))],
            "cover": cover_of(folder, video), "video": video,
            "videoDate": video_meta(folder, info, video)[0], "videoLength": video_meta(folder, info, video)[1],
            "info": next((image(p, keep_original=False) for p in files(folder, IMG) if p.stem.lower() in ("info", "공연정보")), None),
            "photos": [image(p, kind="show", work=wid) for p in files(folder / "photos", IMG)],
            "cards": [image(p, keep_original=False) for p in files(folder / "cardnews", IMG)],
        }
        works.append(w)
        print(f"  작품 {title}: 사진 {len(w['photos'])}, 카드뉴스 {len(w['cards'])}, 영상 {'있음' if w['video'] else '없음'}")
    return works


def subfolders(base: Path):
    if not base.exists():
        return []
    return [f for f in sorted(base.iterdir(), key=natural) if f.is_dir() and not f.name.startswith((".", "@", "#"))]


def strip_no(name: str) -> str:
    m = re.match(r"^\d+[_ .-]+(.+)$", name)
    return m.group(1) if m else name


def film(folder: Path, default_title: str, need_video=True):
    info = read_kv(folder / "info.txt")
    v = video_of(folder, info)
    if not v and (need_video or not cover_of(folder)):
        return None
    return {"title": info.get("제목") or default_title, "season": info.get("시즌", ""),
            "desc": info.get("설명", ""), "chapters": info["장면"], "cover": cover_of(folder, v), "video": v,
            "date": video_meta(folder, info, v)[0], "length": video_meta(folder, info, v)[1],
            "overlay": info.get("표지글", "") != "숨김"}


def build_films(name: str, default_title: str, need_video=True):
    """promo/, making/ : 하위 폴더마다 영상 1편. 하위 폴더가 없으면 폴더 자체를 1편으로 읽음."""
    base = ROOT / name
    subs = subfolders(base)
    items = [film(f, strip_no(f.name), need_video) for f in subs] if subs else ([film(base, default_title, need_video)] if base.exists() else [])
    items = [x for x in items if x]
    print(f"  {name}: 영상 {len(items)}편")
    return items


def build_videos():
    """videos/ : 날짜별 공연 영상. 하위 폴더 1개 = 영상 1편.
    info.txt — 제목, 작품(작품 이름), 구분(공연/홍보), 날짜(2026-12-18), 시간(20:00), 길이(05:12), 영상(유튜브 주소)"""
    items = []
    for f in subfolders(ROOT / "videos"):
        info = read_kv(f / "info.txt")
        v = video_of(f, info)
        if not v:
            continue
        t = info["시간"][0]["time"] if info["시간"] else ""
        items.append({"title": info.get("제목", ""), "work": info.get("작품", ""),
                      "kind": "promo" if "홍보" in info.get("구분", "") else "show",
                      "date": video_meta(f, info, v)[0], "time": t,
                      "length": video_meta(f, info, v)[1], "season": info.get("시즌", ""),
                      "cover": cover_of(f, v), "video": v})
    print(f"  videos: 영상 {len(items)}편")
    return items


def main():
    print(f"사이트 폴더: {ROOT}")
    s = read_kv(ROOT / "site.txt")
    kv = ROOT / s.get("키비주얼", "keyvisual.jpg")
    works = build_works()
    phototime = [image(p, kind="phototime") for p in files(ROOT / "phototime", IMG)]
    photos = [image(p, kind="show") for p in files(ROOT / "photos", IMG)]
    out = {
        "site": {
            "name": s.get("사이트명", "하이원 시그니처 미디어 공연"), "season": s.get("시즌", ""),
            "intro": s.get("소개", ""), "venue": s.get("공연장", ""), "address": s.get("주소", ""),
            "time": s.get("공연시간", ""), "email": s.get("이메일", ""), "phone": s.get("전화", ""),
            "spot": s.get("상세위치", ""), "period": s.get("운영기간", ""), "fee": s.get("관람료", ""),
            "team": s.get("문의부서", ""), "runtime": s.get("러닝타임", ""),
            "sns": [{"name": k, "url": s[k]} for k in ("인스타그램", "유튜브", "페이스북", "블로그", "홈페이지")
                    if s.get(k, "").startswith("http")],
            "map": s.get("지도검색어", "") or s.get("주소", ""),
            "originals": s.get("원본받기", "허용") != "숨김",
            "keyvisual": image(kv, keep_original=False) if kv.exists() else None,
        },
        "updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "works": works, "photos": photos, "phototime": phototime,
        "promos": build_films("promo", "공연 홍보영상", need_video=False),
        "videos": build_videos(),
    }
    (ROOT / "data").mkdir(exist_ok=True)
    tmp = ROOT / "data" / "archive.json.tmp"
    tmp.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(ROOT / "data" / "archive.json")
    print(f"완료: 작품 {len(works)}편, 공연 사진 {len(photos) + sum(len(w['photos']) for w in works)}장, "
          f"포토타임 {len(phototime)}장, 카드뉴스 {sum(1 for w in works if w['cards'])}종")


if __name__ == "__main__":
    main()
