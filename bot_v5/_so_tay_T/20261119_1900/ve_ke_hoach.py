"""Ảnh kế hoạch H4 BTC + ETH cho plan T = 19/11 19:00 (bot trả lời 22:56), vẽ SAU buổi live 20/11.
Nến ≤ T_CAT từ cache Binance perp (dữ liệu bot đã dùng); vùng / mốc / đường đi lấy từ bot_v5/doi_chieu/2026-11-19_<MÃ>_2.md.
Nến rỗng bên phải = giá thật sau T tới T_THAT (Binance fapi), chỉ để đối chiếu — không phải dữ liệu bot có lúc nhận định.
Chạy: python -X utf8 bot_v5/_so_tay_T/20261119_1900/ve_ke_hoach.py → bot_v5/doi_chieu/2026-11-19_<MÃ>_2.png"""
import csv
import datetime as dt
import json
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(GOC / "cong_cu"))
from chi_bao import ema  # noqa: E402

T_CAT = dt.datetime(2026, 11, 19, 19, 0)  # giờ VN, nến H4 cuối đã đóng
T_THAT = dt.datetime(2026, 11, 20, 11, 0)  # nến thật sau T vẽ tới đây (đã đóng lúc vẽ)
VN = dt.timedelta(hours=7)
SO_NEN, SO_O_TUONG_LAI = 48, 12
F = lambda n, dam=False: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if dam else "C:/Windows/Fonts/arial.ttf", n)
NEN, CHU, CHU_NHAT, LUOI = (255, 255, 255), (30, 41, 59), (100, 116, 139), (232, 236, 241)
MAU = {"short": (229, 57, 53), "luot": (245, 124, 0), "dich": (0, 137, 123), "tranh": (120, 130, 145),
       "xanh": (38, 166, 154), "do": (239, 83, 80), "e34": (230, 180, 60),
       "e89": (55, 110, 150), "e200": (123, 63, 196), "duong": (25, 42, 70)}

KE_HOACH = {
    "BTC": dict(
        tieu_de="BTCUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="Plan tại T = 19/11 19:00 (bot trả lời 22:56) · hành động: CHỜ hồi lên rồi lướt short, không short đuổi 62–63k, "
            "không long · thật tới 20/11 11:00: không hồi (cao nhất 64,055), về 61,256",
        vung=[(72200, 73100, "short", "SHORT chủ lực 2: 72,200–73,100"),
              (69700, 70200, "short", "SHORT chủ lực 1: 69,700–70,200"),
              (64900, 65400, "luot", "SHORT lướt 64,900–65,400 (chặng 1)"),
              (62000, 63000, "tranh", "TRÁNH short đuổi 62,000–63,000"),
              (62000, 62400, "dich", "Đích H4 62,000–62,400 (hạn 20/11 19:00)"),
              (59700, 60700, "dich", "Đích D1 59,700–60,700 (~22–23/11)"),
              (57800, 58600, "dich", "Đích W1 57,800–58,600 (~03/12)")],
        moc=[(65426, "Mốc sai H4: nến H4 ĐÓNG > 65,426", True),
             (65680, "D1: nến D1 ĐÓNG > 65,680", False),
             (66924, "W1: nến W1 ĐÓNG > 66,924", False)],
        duong=[("2026-11-20 07:00", 65150, "Chặng 1: hồi 64,9–65,4k"),
               ("2026-11-20 19:00", 62200, "Chặng 2: đích H4 ~62,2k"),
               ("2026-11-21 19:00", 60700, "→ đích D1")],
        hom_nay=["Không short đuổi 62–63k, không long bắt đáy", "Không vào giữa 62,4–64,9k",
                 "Hồi 64,9–65,4k → lướt SHORT khi H1 bị từ chối"],
        ngay_mai=["Chốt bớt short ở 62,4k (non trên râu 62,360)", "Phần còn lại chờ 60,7k rồi 59,7k",
                  "Chủ lực chỉ short 69,7–70,2k + 72,2–73,1k"],
        doi=["H4 ĐÓNG > 65,426 → bỏ lướt short", "D1 ĐÓNG > 65,680 → hết view giảm D1",
             "W1 ĐÓNG > 66,924 → hết view giảm tuần"]),
    "ETH": dict(
        tieu_de="ETHUSDT perp · H4 · plan bot v5 — H4 GIẢM · D1 GIẢM · W1 GIẢM",
        phu="Plan tại T = 19/11 19:00 (bot trả lời 22:56) · đi theo BTC, H4 kẹt tam giác · hành động: CHỜ hồi lên rồi lướt short, "
            "không long · thật tới 20/11 11:00: cao nhất 1,816.95, về 1,722.24",
        vung=[(2080, 2110, "short", "SHORT chủ lực 2: 2,080–2,110"),
              (1982, 2004, "short", "SHORT chủ lực 1: 1,982–2,004"),
              (1817, 1835, "luot", "SHORT lướt 1,817–1,835 (chặng 1)"),
              (1750, 1817, "tranh", "KHÔNG VÀO GIỮA 1,750–1,817 (tam giác)"),
              (1709, 1736, "tranh", "TRÁNH short đuổi 1,709–1,736"),
              (1731, 1750, "dich", "Đích H4 1,731–1,750 (hạn 20/11 19:00)"),
              (1709, 1716, "dich", "Đích D1 1,709–1,716 (~22–23/11)")],
        moc=[(1835.5, "Mốc sai H4: nến H4 ĐÓNG > 1,835.5", True),
             (1866, "D1: nến D1 ĐÓNG > 1,866", False),
             (2030, "W1: nến W1 ĐÓNG > 2,030", False)],
        ngoai_khung="Đích W1 1,504–1,511 (ngoài khung ảnh)",
        duong=[("2026-11-20 07:00", 1826, "Chặng 1: hồi 1,817–1,835"),
               ("2026-11-20 19:00", 1740, "Chặng 2: đích H4 ~1,74k"),
               ("2026-11-21 19:00", 1712, "→ đích D1")],
        hom_nay=["Trong tam giác: chờ nến đóng ra khỏi biên", "Không short đuổi 1,71–1,74k, không long",
                 "Hồi 1,817–1,835 → lướt SHORT khi H1 bị từ chối"],
        ngay_mai=["Chốt bớt short ở 1,752 (non trên râu 1,750)", "Phần còn lại chờ 1,716",
                  "Chủ lực chỉ short 1,982–2,004 + 2,080–2,110"],
        doi=["H4 ĐÓNG > 1,835.5 → bỏ lướt short", "D1 ĐÓNG > 1,866 → hết view giảm D1",
             "W1 ĐÓNG > 2,030 → hết view giảm tuần"]),
}


def lay_nen(ma):
    with open(GOC / f"bot_v5/cache/binance_fapi_{ma}USDT_4H.csv", encoding="utf-8") as f:
        ds = [dict(mo=dt.datetime.strptime(r["mo_utc"], "%Y-%m-%d %H:%M") + VN,
                   dong=dt.datetime.strptime(r["dong_utc"], "%Y-%m-%d %H:%M") + VN,
                   o=float(r["open"]), h=float(r["high"]), l=float(r["low"]), c=float(r["close"]), v=float(r["vol"]))
              for r in csv.DictReader(f)]
    ds = [n for n in ds if n["dong"] <= T_CAT][-2500:]  # cửa sổ cố định như ngu_canh.py
    assert ds[-1]["dong"] == T_CAT, ds[-1]["dong"]
    for ten, cot, k in (("e34", "c", 34), ("e34h", "h", 34), ("e34l", "l", 34), ("e89", "c", 89), ("e200", "c", 200)):
        for n, g in zip(ds, ema([n[cot] for n in ds], k)):
            n[ten] = g
    return ds[-SO_NEN:]


def lay_that(ma):
    bat_dau = int((T_CAT - VN).replace(tzinfo=dt.timezone.utc).timestamp() * 1000)
    url = f"https://fapi.binance.com/fapi/v1/klines?symbol={ma}USDT&interval=4h&startTime={bat_dau}&limit=30"
    ds = []
    for k in json.load(urllib.request.urlopen(url, timeout=20)):
        mo = dt.datetime.fromtimestamp(k[0] / 1000, dt.timezone.utc).replace(tzinfo=None) + VN
        if mo + dt.timedelta(hours=4) <= T_THAT:
            ds.append(dict(mo=mo, o=float(k[1]), h=float(k[2]), l=float(k[3]), c=float(k[4])))
    return ds


def so(g):
    return f"{g:,.0f}" if g >= 1000 else f"{g:,.1f}"


def ve(ma, kh):
    nen, that = lay_nen(ma), lay_that(ma)
    W, H = 1720, 1080
    im = Image.new("RGBA", (W, H), NEN + (255,))
    d = ImageDraw.Draw(im)
    trai, x_t, x_f, tren, duoi = 80, 900, 1300, 118, 760
    vt, vd = 790, 900
    w = (x_t - trai) / len(nen)
    wf = (x_f - x_t) / SO_O_TUONG_LAI

    gia = [n["h"] for n in nen + that] + [n["l"] for n in nen + that] + [g for v in kh["vung"] for g in v[:2]] + \
          [m[0] for m in kh["moc"]] + [p[1] for p in kh["duong"]]
    thap, cao = min(gia), max(gia)
    dem = (cao - thap) * 0.03
    thap, cao = thap - dem, cao + dem
    y = lambda g: duoi - (g - thap) / (cao - thap) * (duoi - tren)
    x_luc = lambda t: x_t + (t - T_CAT).total_seconds() / 14400 * wf

    # lưới giá + nền vùng tương lai
    d.rectangle((x_t, tren - 30, x_f, duoi), fill=(244, 247, 252))
    buoc_g = 10 ** len(str(int((cao - thap) / 8))) / 10
    buoc_g = next(b for b in (buoc_g, buoc_g * 2, buoc_g * 2.5, buoc_g * 5, buoc_g * 10) if (cao - thap) / b <= 12)
    g = (thap // buoc_g + 1) * buoc_g
    while g < cao:
        d.line((trai, y(g), x_f, y(g)), fill=LUOI)
        if abs(y(g) - y(nen[-1]["c"])) > 16:
            d.text((8, y(g) - 8), so(g), font=F(14), fill=CHU_NHAT)
        g += buoc_g

    # vùng (tô mờ), vùng tránh gạch chéo
    phu = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dp = ImageDraw.Draw(phu)
    for lo, hi, loai, _ in kh["vung"]:
        x0 = trai if loai in ("short", "tranh") else x_t
        if loai == "tranh":
            for k in range(int(x0) - int(y(lo) - y(hi)), x_f, 12):
                dp.line((k, y(lo), k + (y(lo) - y(hi)), y(hi)), fill=MAU["tranh"] + (70,), width=1)
            dp.rectangle((x0, y(hi), x_f, y(lo)), outline=MAU["tranh"] + (110,))
        else:
            dp.rectangle((x0, y(hi), x_f, y(lo)), fill=MAU[loai] + (48 if loai != "dich" else 60,))
    mat_na = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mat_na).rectangle((trai, tren - 30, x_f, duoi), fill=255)
    im.paste(phu, (0, 0), Image.composite(phu, Image.new("RGBA", (W, H)), mat_na))
    d = ImageDraw.Draw(im)

    # dải EMA34 H/L + EMA
    da_giac = [(trai + w * (i + 0.5), y(n["e34h"])) for i, n in enumerate(nen)] + \
              [(trai + w * (i + 0.5), y(n["e34l"])) for i, n in reversed(list(enumerate(nen)))]
    lop = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lop).polygon(da_giac, fill=(150, 160, 175, 55))
    cat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cat.paste(lop, (0, 0), mat_na)
    im = Image.alpha_composite(im, cat)
    d = ImageDraw.Draw(im)
    for ten in ("e34", "e89", "e200"):
        diem = [(trai + w * (i + 0.5), y(n[ten])) for i, n in enumerate(nen) if thap < n[ten] < cao]
        if len(diem) > 1:
            d.line(diem, fill=MAU[ten], width=2)

    # nến + volume
    vmax = max(n["v"] for n in nen)
    for i, n in enumerate(nen):
        x = trai + w * (i + 0.5)
        mau = MAU["xanh"] if n["c"] >= n["o"] else MAU["do"]
        d.line((x, y(n["h"]), x, y(n["l"])), fill=mau, width=1)
        d.rectangle((x - w * 0.36, min(y(n["o"]), y(n["c"])), x + w * 0.36, max(y(n["o"]), y(n["c"])) + 1), fill=mau)
        d.rectangle((x - w * 0.36, vd - (vd - vt) * n["v"] / vmax, x + w * 0.36, vd),
                    fill=tuple(int(c + (255 - c) * 0.35) for c in mau))
        if n["mo"].hour == 7:
            d.text((x - 16, vd + 6), n["mo"].strftime("%d/%m"), font=F(13), fill=CHU_NHAT)
    d.text((trai, vt - 20), "Volume H4", font=F(13), fill=CHU_NHAT)

    # vạch T + ranh giới ngày trong vùng tương lai
    for yy in range(tren - 30, duoi, 10):
        d.line((x_t, yy, x_t, yy + 5), fill=(90, 100, 120), width=1)
    d.text((x_t + 6, tren - 28), f"T = {T_CAT:%d/%m %H:%M} VN · bên phải: dự kiến (trục giãn ×2)", font=F(13, True),
           fill=CHU)
    for ngay, nhan in ((dt.datetime(2026, 11, 20), "20/11"), (dt.datetime(2026, 11, 21), "21/11")):
        xn = x_luc(ngay)
        for yy in range(tren - 8, duoi, 8):
            d.line((xn, yy, xn, yy + 4), fill=(170, 180, 195))
        d.text((xn + 5, tren - 8), nhan, font=F(13, True), fill=CHU_NHAT)
    for ngay in (dt.datetime(2026, 11, 20, 7), dt.datetime(2026, 11, 21, 7)):
        d.text((x_luc(ngay) - 22, duoi + 4), "D1 đóng", font=F(12), fill=CHU_NHAT)

    # mốc sai
    for g, nhan, lien in kh["moc"]:
        if lien:
            d.line((trai, y(g), x_f, y(g)), fill=MAU["short"], width=2)
        else:
            for x in range(trai, x_f, 12):
                d.line((x, y(g), x + 6, y(g)), fill=(183, 28, 28), width=2)

    # nến thật sau T: thân rỗng, vẽ trước đường đi để đường đi nằm trên
    for n in that:
        x = x_luc(n["mo"]) + wf / 2
        mau = MAU["xanh"] if n["c"] >= n["o"] else MAU["do"]
        d.line((x, y(n["h"]), x, min(y(n["o"]), y(n["c"]))), fill=mau, width=2)
        d.line((x, max(y(n["o"]), y(n["c"])), x, y(n["l"])), fill=mau, width=2)
        d.rectangle((x - wf * 0.3, min(y(n["o"]), y(n["c"])), x + wf * 0.3, max(y(n["o"]), y(n["c"])) + 1),
                    outline=mau, width=2, fill=(255, 255, 255))
    if that:
        day = min(that, key=lambda n: n["l"])
        nhan = f"thật: đáy {so(day['l'])}"
        x = x_luc(day["mo"]) + wf / 2
        tw = d.textlength(nhan, font=F(13, True))
        d.rectangle((x - tw / 2 - 3, y(day["l"]) + 3, x + tw / 2 + 3, y(day["l"]) + 20), fill=NEN)
        d.text((x - tw / 2, y(day["l"]) + 4), nhan, font=F(13, True), fill=MAU["do"])

    # đường đi dự kiến
    c = nen[-1]["c"]
    diem = [(trai + w * (len(nen) - 0.5), y(c))] + [(x_luc(dt.datetime.strptime(t, "%Y-%m-%d %H:%M")), y(g))
                                                     for t, g, _ in kh["duong"]]
    for (xa, ya), (xb, yb) in zip(diem, diem[1:]):
        dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
        for k in range(0, int(dai), 12):
            p, q = k / dai, min(k + 7, dai) / dai
            d.line((xa + (xb - xa) * p, ya + (yb - ya) * p, xa + (xb - xa) * q, ya + (yb - ya) * q),
                   fill=MAU["duong"], width=3)
    (xa, ya), (xb, yb) = diem[-2], diem[-1]
    dai = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
    ux, uy = (xb - xa) / dai, (yb - ya) / dai
    d.polygon([(xb, yb), (xb - 18 * ux - 8 * uy, yb - 18 * uy + 8 * ux), (xb - 18 * ux + 8 * uy, yb - 18 * uy - 8 * ux)],
              fill=MAU["duong"])
    for (x, yy), (_, g, nhan) in zip(diem[1:-1], kh["duong"][:-1]):
        d.ellipse((x - 4, yy - 4, x + 4, yy + 4), fill=MAU["duong"])
        if nhan:
            tw = d.textlength(nhan, font=F(13, True))
            # chặng 2 đặt trên-phải: bên trái là chỗ nến thật sau T
            xx, y2 = (x - tw / 2, yy - 24) if nhan.startswith("Chặng 1") else (x + 8, yy - 22)
            d.rectangle((xx - 3, y2 - 1, xx + tw + 3, y2 + 16), fill=(244, 247, 252))
            d.text((xx, y2), nhan, font=F(13, True), fill=MAU["duong"])
    d.ellipse((diem[0][0] - 6, diem[0][1] - 6, diem[0][0] + 6, diem[0][1] + 6), fill=(255, 193, 7), outline=CHU)
    s = so(c)
    d.rectangle((2, y(c) - 11, 74, y(c) + 11), fill=CHU)
    d.text((38 - d.textlength(s, font=F(14, True)) / 2, y(c) - 9), s, font=F(14, True), fill=NEN)

    # nhãn vùng / mốc bên phải, tránh chồng nhau
    nhan_ds = [(y((lo + hi) / 2), MAU[loai] if loai != "tranh" else CHU_NHAT, nhan) for lo, hi, loai, nhan in kh["vung"]]
    nhan_ds += [(y(g), (183, 28, 28), nhan) for g, nhan, _ in kh["moc"]]
    nhan_ds.sort()
    y_cuoi = -99
    for yy, mau, nhan in nhan_ds:
        yy = max(yy - 8, y_cuoi + 18)
        d.text((x_f + 10, yy), nhan, font=F(14, True), fill=mau)
        y_cuoi = yy
    if kh.get("ngoai_khung"):
        d.text((x_f + 10, duoi - 4), "↓ " + kh["ngoai_khung"], font=F(13, True), fill=MAU["dich"])

    # chú giải
    gx, gy = x_f + 10, vt
    for mau, nhan in ((MAU["e34"], "EMA34 (+ dải H/L xám)"), (MAU["e89"], "EMA89"), (MAU["e200"], "EMA200"),
                      ((183, 28, 28), "Mốc sai (nến ĐÓNG qua)"), (MAU["duong"], "Đường đi dự kiến")):
        d.line((gx, gy + 8, gx + 22, gy + 8), fill=mau, width=3)
        d.text((gx + 30, gy), nhan, font=F(13), fill=CHU)
        gy += 20
    d.rectangle((gx + 6, gy + 2, gx + 16, gy + 14), outline=MAU["do"], width=2)
    d.text((gx + 30, gy), f"Nến thật sau T, tới {T_THAT:%d/%m %H:%M} (vẽ sau)", font=F(13), fill=CHU)

    # tiêu đề + 3 khối kế hoạch
    d.text((trai, 18), kh["tieu_de"], font=F(25, True), fill=CHU)
    d.text((trai, 54), kh["phu"], font=F(14), fill=CHU_NHAT)
    cot = [("ĐÊM 19/11 → SÁNG 20/11", kh["hom_nay"], (245, 124, 0)), ("20/11 → 21/11", kh["ngay_mai"], MAU["dich"]),
           ("ĐỔI KẾ HOẠCH KHI (nến ĐÓNG)", kh["doi"], (183, 28, 28))]
    rong = (W - 2 * trai + 40) / 3
    for k, (td, dong, mau) in enumerate(cot):
        x0 = trai - 20 + k * rong
        d.rounded_rectangle((x0, 935, x0 + rong - 14, 1052), radius=8, outline=mau, width=2, fill=(250, 251, 253))
        d.text((x0 + 12, 943), td, font=F(16, True), fill=mau)
        for j, s in enumerate(dong):
            d.text((x0 + 12, 970 + j * 25), "• " + s, font=F(14), fill=CHU)
    chan = (f"Nến Binance USDT-M perp đã đóng ≤ {T_CAT:%d/%m %H:%M} VN (nến rỗng: thật sau T) · bot v5 · "
            "đường đi là kịch bản chính, không phải lời khuyên đầu tư")
    d.text((W - 20 - d.textlength(chan, font=F(12)), 1060), chan, font=F(12), fill=CHU_NHAT)

    ra = GOC / f"bot_v5/doi_chieu/2026-11-19_{ma}_2.png"
    im.convert("RGB").save(ra)
    print(ra, "· đóng", so(c), "· EMA34/89/200 =", so(nen[-1]["e34"]), so(nen[-1]["e89"]), so(nen[-1]["e200"]),
          "· nến thật:", len(that), "· đáy thật", so(min(n["l"] for n in that)))


if __name__ == "__main__":
    for ma in sys.argv[1:] or KE_HOACH:
        ve(ma, KE_HOACH[ma])
