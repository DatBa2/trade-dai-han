#!/usr/bin/env python3
"""Nối thêm giá Polymarket vào polymarket_fed.csv mà không sửa dòng cũ → hồ sơ của mọi T quá khứ giữ nguyên.

`_tai_polymarket.py` tải lại toàn bộ và ghi đè; file này chỉ THÊM dòng.
- Không tham số: với mỗi chuỗi (token) đã có của kỳ FOMC CHƯA quyết định (hoặc mới quyết định ≤ 2 ngày), thêm các
  điểm mới hơn điểm cuối đã có. Dùng trước khi hỏi live và 1–2 ngày sau mỗi kỳ FOMC (để có điểm đã chốt).
- `--them <kỳ> <slug>`: khởi tạo chuỗi của một kỳ MỚI chưa có trong file (vd `--them 2027-06 fed-decision-in-june-…`):
  lấy event từ gamma theo slug, mỗi market một chuỗi, nhãn `ket_qua` = `groupItemTitle`, từ `startDate` của event tới
  giờ hiện tại. Kỳ = "%Y-%m" theo giờ ET của ngày quyết định, phải có sẵn dòng FOMC trong lich_kinh_te_<năm>.csv.
  Nhớ thêm slug vào dict `S` của `_tai_polymarket.py`.

Chạy: python -X utf8 du_lieu/tin_tuc/_noi_polymarket.py [--them <kỳ> <slug>]
"""
import argparse, csv, datetime as dt, io, json, sys, time, urllib.request
from pathlib import Path

DAY = Path(__file__).resolve().parent
sys.path.insert(0, str(DAY.parent.parent / "cong_cu"))
import tin_tuc  # noqa: E402

TEP = DAY / "polymarket_fed.csv"
URL = "https://clob.polymarket.com/prices-history?market={}&startTs={}&endTs={}&fidelity=60"
GAMMA = "https://gamma-api.polymarket.com/events?slug={}"
KHUC = 14 * 86400  # API chỉ trả tối đa 14 ngày mỗi lần gọi (NGUON.md)
DANG = "%Y-%m-%dT%H:%M:%SZ"
# nhãn mà TEN_KQ / THU_TU_KQ trong bot_v5/ngu_canh.py biết; nhãn khác vẫn ghi nhưng hồ sơ sẽ hiện thô + xếp cuối
KQ_BIET = {"No change", "25 bps decrease", "50+ bps decrease", "25 bps increase", "25+ bps increase", "50+ bps increase"}


def _ts(s):
    return int(dt.datetime.strptime(s, DANG).replace(tzinfo=dt.timezone.utc).timestamp())


def _json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def _lich_su(tid, a, b):
    ra = {}
    while a < b:
        for p in _json(URL.format(tid, a, min(a + KHUC, b))).get("history", []):
            ra[p["t"]] = p["p"]
        a += KHUC
        time.sleep(1)
    return ra


def _doc():
    tho = TEP.read_bytes().decode("utf-8")
    xuong = "\r\n" if "\r\n" in tho else "\n"
    dong = list(csv.reader(io.StringIO(tho, newline="")))
    return xuong, dong[0], dong[1:]


def _ghi(xuong, dau, dong):
    dong.sort(key=lambda r: (r[1], r[2], r[0]))  # cùng thứ tự file đang có → dòng cũ không xê dịch
    ra = io.StringIO(newline="")
    w = csv.writer(ra, lineterminator=xuong)
    w.writerow(dau)
    w.writerows(dong)
    tam = TEP.with_suffix(".csv.tmp")
    tam.write_bytes(ra.getvalue().encode("utf-8"))
    tam.replace(TEP)


def _quyet_dinh():
    """kỳ Polymarket ("%Y-%m" theo giờ ET) → epoch giờ quyết định FOMC trong lịch."""
    return {"%d-%02d" % (e["ts_utc"].astimezone(tin_tuc.ET).year, e["ts_utc"].astimezone(tin_tuc.ET).month):
            int(e["ts_utc"].timestamp()) for e in tin_tuc._nap()["ev"] if e["su_kien"] == "FOMC"}


def noi():
    xuong, dau, dong = _doc()
    cuoi = {}  # token → (ts cuối, kỳ, kết quả)
    for ts, ky, kq, _p, tid in dong:
        if tid not in cuoi or ts > cuoi[tid][0]:
            cuoi[tid] = (ts, ky, kq)
    bay_gio = int(time.time())
    quyet_dinh = _quyet_dinh()
    them = 0
    for tid, (ts, ky, kq) in sorted(cuoi.items(), key=lambda z: (z[1][1], z[1][2])):
        qd = quyet_dinh.get(ky.replace("_phu", ""))
        if qd is None or qd + 2 * 86400 < bay_gio:
            continue
        moi = {t: p for t, p in _lich_su(tid, _ts(ts) + 1, min(bay_gio, qd + 2 * 86400)).items() if t > _ts(ts)}
        for t in sorted(moi):
            dong.append([dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime(DANG), ky, kq, repr(moi[t]), tid])
        them += len(moi)
        print(f"{ky} · {kq}: +{len(moi)} điểm" + (f" (tới {dong[-1][0]}, giá {dong[-1][3]})" if moi else f" (vẫn dừng ở {ts})"))
    if not them:
        print("Không có điểm mới.")
        return
    _ghi(xuong, dau, dong)
    print(f"→ thêm {them} dòng vào {TEP.name}")


def them_ky(ky, slug):
    xuong, dau, dong = _doc()
    if any(r[1] == ky for r in dong):
        sys.exit(f"Kỳ {ky} đã có trong {TEP.name} → chạy không tham số để nối tiếp.")
    qd = _quyet_dinh().get(ky)
    if qd is None:
        sys.exit(f"lich_kinh_te_*.csv chưa có FOMC của kỳ {ky} → bổ sung lịch trước (không có thì chế độ nối bỏ qua kỳ này).")
    ds = _json(GAMMA.format(slug))
    if not ds:
        sys.exit(f"gamma không trả event nào cho slug {slug}")
    ev = ds[0]
    a = int(dt.datetime.fromisoformat(ev["startDate"].replace("Z", "+00:00")).timestamp())
    b = min(int(time.time()), qd + 2 * 86400)
    print(f"{ev['title']} · {slug} · {ev['startDate']} → {dt.datetime.fromtimestamp(b, dt.timezone.utc).strftime(DANG)}")
    co = {r[4] for r in dong}
    them = 0
    for m in ev["markets"]:
        tid, kq = json.loads(m["clobTokenIds"])[0], m.get("groupItemTitle")
        if tid in co:
            sys.exit(f"token của '{kq}' đã có trong file dưới kỳ khác → kiểm lại slug / kỳ.")
        if kq not in KQ_BIET:
            print(f"  ⚠ nhãn '{kq}' không có trong TEN_KQ của bot_v5/ngu_canh.py")
        diem = _lich_su(tid, a, b)
        for t in sorted(diem):
            dong.append([dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime(DANG), ky, kq, repr(diem[t]), tid])
        them += len(diem)
        print(f"  {kq}: +{len(diem)} điểm" + (f" ({dong[-len(diem)][0]} → {dong[-1][0]}, giá cuối {dong[-1][3]})" if diem else ""))
    if not them:
        print("Không có điểm nào.")
        return
    _ghi(xuong, dau, dong)
    print(f"→ thêm {them} dòng kỳ {ky} vào {TEP.name}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--them", nargs=2, metavar=("KY", "SLUG"), help="khởi tạo chuỗi của một kỳ mới")
    a = ap.parse_args()
    if a.them:
        them_ky(*a.them)
    else:
        noi()
