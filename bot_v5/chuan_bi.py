#!/usr/bin/env python3
"""Chuẩn bị MỌI dữ liệu cho một lần `/nhan-dinh` bằng một lệnh (thay cho việc gọi tay từng script).

  python -X utf8 bot_v5/chuan_bi.py live BTC ETH              # T = nến H4 vừa đóng; nến chưa chốt thì tự chờ
  python -X utf8 bot_v5/chuan_bi.py "2026-09-21 11:00" BTC    # T quá khứ: không nối Polymarket, không chụp web
Tuỳ chọn: --khung 4H (15m / 1H / 4H / 1D / 1W) · --khong-web · --khong-vang

Làm lần lượt, phần độc lập chạy song song:
  1. sổ tay lọc theo T (`so_tay_den.py`) → `_so_tay_T/<YYYYMMDD_HHMM>/` (+ `gon/`);
  2. hỏi live (giờ hiện tại − T ≤ 4 giờ): nối Polymarket (`du_lieu/tin_tuc/_noi_polymarket.py`) rồi chụp web
     (`chup_ngoai.py`) chạy nền trong lúc lấy hồ sơ;
  3. hồ sơ từng mã (`ngu_canh.py`; mã đầu trước vì mã khác đọc nến BTC, còn lại song song) + vàng H4 8 nến →
     `_so_tay_T/<MÃ>[_<KHUNG>]_<YYYYMMDD_HHMM>.md` (bản đã dùng, lưu làm bằng chứng) và bản đọc nhanh `…_gon.md`;
  4. in đường dẫn mọi thứ vừa tạo + cảnh báo. Exit 1 nếu hồ sơ của mã nào lỗi.
Script chỉ gọi các script sẵn có → mọi bất biến (cắt ở nến đã đóng ≤ T, lọc sổ tay) nằm nguyên trong các script đó.
"""
import argparse, datetime as dt, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DAY = Path(__file__).resolve().parent
GOC = DAY.parent
sys.path.insert(0, str(DAY))
sys.path.insert(0, str(GOC / "cong_cu"))
import nen as NG  # noqa: E402
import ngu_canh as NC  # noqa: E402
import so_tay_den  # noqa: E402

LIVE_GIO = 4
PY = [sys.executable, "-X", "utf8"]


def chay(lenh, ra=None):
    r = subprocess.run(PY + lenh, cwd=GOC, capture_output=True, text=True, encoding="utf-8")
    if ra is not None and r.returncode == 0:
        ra.write_text(r.stdout, encoding="utf-8", newline="\n")
    return r


def ho_so(ma, khung, t_str, stamp, so_nen=None):
    ten = f"{ma}_{stamp}" if khung == "4H" else f"{ma}_{khung}_{stamp}"
    day, gon = so_tay_den.RA_MAC_DINH / f"{ten}.md", so_tay_den.RA_MAC_DINH / f"{ten}_gon.md"
    them = ["--so-nen", str(so_nen)] if so_nen else []
    r = chay(["bot_v5/ngu_canh.py", ma, khung, t_str] + them, day)
    if r.returncode == 0 and not so_nen:
        chay(["bot_v5/ngu_canh.py", ma, khung, t_str, "--offline", "--gon"], gon)
    return ma, day, (gon if not so_nen else None), r


def main():
    ap = argparse.ArgumentParser(description="Chuẩn bị dữ liệu cho một lần nhận định")
    ap.add_argument("t", help='"live" hoặc "YYYY-MM-DD HH:MM" giờ VN')
    ap.add_argument("ma", nargs="+")
    ap.add_argument("--khung", default="4H")
    ap.add_argument("--khong-web", action="store_true")
    ap.add_argument("--khong-vang", action="store_true")
    a = ap.parse_args()
    khung = NC.CHUAN_KHUNG.get(a.khung.upper(), a.khung)
    ds_ma = [m.upper() for m in a.ma]
    if a.t.lower() == "live":
        t = NG.mo_nen_chua(int(time.time()), khung)  # giờ đóng của nến đã đóng gần nhất
        cho = t + NG.TRE_CHOT + 6 - time.time()
        if cho > 0:
            print(f"nến {khung} đóng {NC.vn(t)} VN vừa đóng — chờ {cho:.0f} giây cho sàn chốt…", flush=True)
            time.sleep(cho)
    else:
        t = NC.doc_t(a.t)
    t_str = NC.vn(t)
    live = 0 <= time.time() - t <= LIVE_GIO * 3600
    stamp = dt.datetime.fromtimestamp(t, NG.VN).strftime("%Y%m%d_%H%M")
    canh_bao = []
    print(f"T = {t_str} VN · khung {khung} · mã {', '.join(ds_ma)} · {'LIVE' if live else 'T QUÁ KHỨ (không web, không agent phụ)'}")

    so_tay_den.tao(t_str, in_ra=False)
    web = None
    if live:
        r = chay(["du_lieu/tin_tuc/_noi_polymarket.py"])
        if r.returncode:
            canh_bao.append("không nối được Polymarket: " + (r.stderr or r.stdout).strip()[-200:])
        if not a.khong_web:
            web = subprocess.Popen(PY + ["bot_v5/chup_ngoai.py"], cwd=GOC, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   text=True, encoding="utf-8")
    viec = [(m, khung, None) for m in ds_ma[1:]]
    if not a.khong_vang and "VANG" not in ds_ma:
        viec.append(("VANG", "4H", 8))
    kq = [ho_so(ds_ma[0], khung, t_str, stamp)]
    with ThreadPoolExecutor(max_workers=4) as ex:
        kq += list(ex.map(lambda v: ho_so(v[0], v[1], t_str, stamp, v[2]), viec))

    print(f"\nSổ tay đã lọc (đọc bản gọn): {so_tay_den.RA_MAC_DINH / stamp / 'gon'}")
    loi = False
    for ma, day, gon, r in kq:
        if r.returncode:
            la_phu = ma == "VANG" and "VANG" not in ds_ma
            loi = loi or not la_phu
            print(f"✗ {ma}: {(r.stderr or r.stdout).strip()[-300:]}")
            continue
        gia = next((x for x in day.read_text(encoding="utf-8").split("\n") if "giá đóng cuối" in x), "")
        print(f"✓ {ma}: {gon or day}" + (f"  (đầy đủ: {day.name})" if gon else "") + f"\n    {gia.strip('- ')}")
        if r.stderr.strip():
            canh_bao.append(f"{ma}: {r.stderr.strip()[-300:]}")
    if web:
        ra, _ = web.communicate()
        dong = [x for x in ra.strip().split("\n") if x.strip()]
        print("Web chụp: " + (dong[-1].lstrip("■ ") if dong else "không có đầu ra"))
        canh_bao += [x for x in dong if x.startswith("✗")]
    elif live:
        print("Web chụp: bỏ qua (--khong-web)")
    for c in canh_bao:
        print("⚠", c)
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
