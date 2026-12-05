"""Ảnh kế hoạch 04/11: nến H1 thật tới giờ cắt + vùng / mốc của bot (T 11:00) + đường đi dự kiến."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RA = Path(__file__).resolve().parent
GOC = RA.parents[2]
T_CAT = "2026-11-04 14:00"
T_BOT = "2026-11-04 11:00"
SO_NEN = 72
F = lambda n, dam=False: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if dam else "C:/Windows/Fonts/arial.ttf", n)
MAU = {"do": (239, 83, 80), "xanh": (38, 166, 154), "xam": (140, 150, 165), "vang": (255, 202, 40),
       "cam": (255, 140, 40), "lam": (66, 165, 245)}

KE_HOACH = {
    "ETH": dict(
        nguon="Binance perp ETHUSDT",
        vung=[(2280, 2295, "do", "VÙNG SHORT 2,280–2,295 (bot) — giá đang ở đây"),
              (2225, 2250, "xam", "Hỗ trợ 2,225–2,250 — không short đuổi"),
              (2200, 2208, "xanh", "TP1 2,200–2,208 (đích H4)"),
              (2175, 2180, "xanh", "TP2 2,175–2,180"),
              (2150, 2155, "xanh", "TP3 2,150–2,155 (đích D1)")],
        moc=[(2309, "do", True, "H4 ĐÓNG > 2,309 → ĐÓNG short"),
             (2318, "do", False, "D1 ĐÓNG > 2,318 → hết view giảm D1"),
             (2247, "vang", False, "Short của bạn 2,247")],
        duong=[2305, 2203, 2232, 2178, 2192, 2152],
        bay_gio=["GIỮ short 2,247, KHÔNG nhồi", "Chốt dần 2,205 / 2,180 / 2,155", "Né NFP thứ Sáu 06/11 20:30"],
        doi=["H4 ĐÓNG > 2,309 → đóng short", "D1 ĐÓNG > 2,318 → bỏ view giảm D1", "W1 ĐÓNG > 2,392 → bỏ view giảm tuần"],
        video='"hồi lên khoảng 2300 rồi lại đi tiếp" · tuần downtrend, về ~2,000'),
    "ZEC": dict(
        nguon="Binance perp ZECUSDT",
        vung=[(1375, 1395, "xanh", "Đích W1 1,375–1,395"),
              (1270, 1285, "xanh", "Đích D1 1,270–1,285 — giá đang ở đây, chốt bớt long"),
              (1235, 1247, "do", "Cụm cản H4 1,235–1,247 (đích H4 bot) — vừa vượt, chờ test lại"),
              (1180, 1200, "lam", "Fibo 0.5–0.618 nhịp 1,120→1,278.6 (tính sau T)"),
              (1120, 1135, "xanh", "VÙNG LONG 1,120–1,135 (bot)")],
        moc=[(1235, "vang", False, "H4 15:00 ĐÓNG < 1,235 → cú vượt chỉ là râu"),
             (1119, "do", True, "H4 ĐÓNG < 1,119 → hết view tăng")],
        duong=[1284, 1242, 1266, 1246, 1385],
        bay_gio=["KHÔNG SHORT ZEC (tuần tăng, vừa phá cản H4)", "Đang long: chốt bớt ở 1,270–1,285 (đích D1)",
                 "Long thêm khi test lại 1,235–1,247 có nến"],
        doi=["H4 15:00 ĐÓNG < 1,235 → chờ về 1,180–1,200", "H4 ĐÓNG < 1,119 → bỏ view tăng", "W1 ĐÓNG < 1,048 → bỏ view tăng tuần"],
        video="không nhắc ZEC · altcoin: \"con nào cũng chờ gãy, đi sideway\""),
    "VANG": dict(
        nguon="OKX XAU-USDT-SWAP",
        vung=[(4081, 4125, "cam", "Video: \"lên MA200… 41 hai mấy\" rồi kill (EMA200 H4 4,081)"),
              (3976, 4009, "do", "Vùng short bot 3,976–4,009 (giá đã xuyên qua)"),
              (3903, 3910, "xanh", "TP1 3,903–3,910 (đích H4)"),
              (3881, 3889, "xanh", "TP2 3,881–3,889 (đích D1)")],
        moc=[(4047, "do", True, "H4 ĐÓNG > 4,047 → bot thôi short"),
             (4009, "vang", False, "H4 15:00 đóng lại < 4,009 → vùng short dùng lại"),
             (3981, "xam", False, "W1 ĐÓNG > 3,981 → bỏ view giảm tuần")],
        duong=[4072, 4000, 4022, 3906, 3925, 3884],
        bay_gio=["CHƯA SHORT — chờ nến H4 đóng 15:00", "Không short giữa nến tăng volume lớn", "Đang long: chốt"],
        doi=["H4 ĐÓNG > 4,047 → bỏ short (bot)", "H4 đóng < 4,009 + râu trên dài → short khi H1 đỏ",
             "D1 ĐÓNG > 4,009 (07:00 05/11) → bỏ view giảm D1"],
        video='"quét lên MA200… rồi kill, phải thận trọng" · vàng "khó nhai"'),
}


def lay_nen(ma):
    r = subprocess.run([sys.executable, "-X", "utf8", str(GOC / "bot_v5/ngu_canh.py"), ma, "1H", T_CAT,
                        "--json", "--so-nen", str(SO_NEN)], capture_output=True, cwd=GOC)
    h = json.loads(r.stdout.decode("utf-8"))
    assert h["nen_cuoi"]["dong_vn"] == T_CAT
    return next(k["bang"] for k in h["khung_ds"] if k["khung"] == "1H")[-SO_NEN:]


def so(g):
    return f"{g:,.1f}" if g < 100 else f"{g:,.0f}"


def ve(ma, kh):
    nen = lay_nen(ma)
    W, H = 1700, 960
    im = Image.new("RGBA", (W, H), (14, 23, 36, 255))
    phu = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, dp = ImageDraw.Draw(im), ImageDraw.Draw(phu)
    trai, phai_nen, phai, tren, duoi = 80, 1000, 1240, 110, 900
    gia_ds = [n["h"] for n in nen] + [n["l"] for n in nen] + [g for v in kh["vung"] for g in v[:2]] + \
             [m[0] for m in kh["moc"]] + kh["duong"]
    thap, cao = min(gia_ds), max(gia_ds)
    dem = (cao - thap) * 0.04
    thap, cao = thap - dem, cao + dem
    y = lambda g: duoi - (g - thap) / (cao - thap) * (duoi - tren)

    for i in range(9):
        g = thap + (cao - thap) * i / 8
        d.line((trai, y(g), phai, y(g)), fill=(36, 48, 64))
        d.text((10, y(g) - 8), so(g), font=F(14), fill=(150, 160, 175))

    for lo, hi, mau, nhan in kh["vung"]:
        dp.rectangle((trai, y(hi), phai, y(lo)), fill=MAU[mau] + (55,), outline=MAU[mau] + (160,))
    im = Image.alpha_composite(im, phu)
    d = ImageDraw.Draw(im)

    buoc = (phai_nen - trai) / len(nen)
    for i, n in enumerate(nen):
        x = trai + buoc * (i + 0.5)
        mau = MAU["xanh"] if n["c"] >= n["o"] else MAU["do"]
        d.line((x, y(n["h"]), x, y(n["l"])), fill=mau, width=1)
        d.rectangle((x - buoc * 0.35, min(y(n["o"]), y(n["c"])), x + buoc * 0.35,
                     max(y(n["o"]), y(n["c"])) + 1), fill=mau)
        if n["nhan"] == T_BOT:
            xt = trai + buoc * (i + 1)
            for yy in range(tren, duoi, 12):
                d.line((xt, yy, xt, yy + 6), fill=(200, 200, 200))
            d.text((xt - 150, tren - 26), "◄ bot dùng dữ liệu tới 11:00 | sau T ►", font=F(15), fill=(220, 220, 220))
        if n["nhan"].endswith("07:00") or n["nhan"].endswith("19:00"):
            d.text((x - 30, duoi + 8), n["nhan"][8:10] + "/" + n["nhan"][5:7] + " " + n["nhan"][11:], font=F(13),
                   fill=(150, 160, 175))

    for g, mau, lien, nhan in kh["moc"]:
        if lien:
            d.line((trai, y(g), phai, y(g)), fill=MAU[mau], width=3)
        else:
            for x in range(trai, phai, 14):
                d.line((x, y(g), x + 8, y(g)), fill=MAU[mau], width=2)

    c = nen[-1]["c"]
    xs = [phai_nen] + [phai_nen + (phai - 30 - phai_nen) * (k + 1) / len(kh["duong"]) for k in range(len(kh["duong"]))]
    ys = [y(c)] + [y(g) for g in kh["duong"]]
    for k in range(len(xs) - 1):
        d.line((xs[k], ys[k], xs[k + 1], ys[k + 1]), fill=(255, 255, 255), width=3)
    xa, ya, xb, yb = xs[-2], ys[-2], xs[-1], ys[-1]
    d.polygon([(xb, yb), (xb - 14, yb + (-10 if yb > ya else 10)), (xb - 2, yb + (-14 if yb > ya else 14))],
              fill=(255, 255, 255))
    d.ellipse((xs[0] - 6, ys[0] - 6, xs[0] + 6, ys[0] + 6), fill=MAU["vang"])
    d.text((phai_nen + 10, duoi - 24), "đường đi dự kiến (kịch bản chính)", font=F(14), fill=(220, 220, 220))

    def nhan_nen(x, yy, s, mau, phai_canh=False):
        w = d.textlength(s, font=F(15, True))
        if phai_canh:
            x -= w + 6
        d.rectangle((x - 4, yy - 1, x + w + 4, yy + 19), fill=(14, 23, 36), outline=mau)
        d.text((x, yy), s, font=F(15, True), fill=mau)

    for lo, hi, mau, nhan in kh["vung"]:
        nhan_nen(trai + 6, y(hi) + 3, nhan, MAU[mau])
    for g, mau, lien, nhan in kh["moc"]:
        nhan_nen(phai_nen - 6, y(g) - 22, nhan, MAU[mau], phai_canh=True)
    nhan_nen(xs[0] - 12, ys[0] + 10, f"bây giờ {so(c)}", MAU["vang"], phai_canh=True)

    d.text((trai, 22), f"{ma} · H1 · {kh['nguon']} · nến đóng tới 04/11/2026 14:00 VN", font=F(26, True),
           fill=(242, 245, 250))
    d.text((trai, 60), "Vùng / mốc: bot v5 tại T = 11:00 (đã lưu trước khi xem giá sau T) · nến sau T là giá thật · không phải lời khuyên đầu tư",
           font=F(15), fill=(170, 180, 195))

    px = phai + 20
    def khoi(tieu_de, dong, mau, y0):
        d.text((px, y0), tieu_de, font=F(18, True), fill=mau)
        y0 += 30
        for s in dong:
            d.text((px, y0), "• " + s, font=F(15), fill=(230, 235, 240))
            y0 += 26
        return y0 + 18
    yy = khoi("QUYẾT ĐỊNH BÂY GIỜ", kh["bay_gio"], MAU["vang"], tren)
    yy = khoi("ĐỔI QUYẾT ĐỊNH KHI", kh["doi"], MAU["do"], yy)
    d.text((px, yy), "VIDEO FAM 04/11", font=F(18, True), fill=MAU["lam"])
    tu, dong, hien = kh["video"].split(), [], ""
    for t in tu:
        if d.textlength(hien + " " + t, font=F(15)) > W - px - 20:
            dong.append(hien); hien = t
        else:
            hien = (hien + " " + t).strip()
    dong.append(hien)
    for k, s in enumerate(dong):
        d.text((px, yy + 30 + k * 24), s, font=F(15), fill=(230, 235, 240))

    ra = RA / f"{ma}_H1_ke_hoach.png"
    im.convert("RGB").save(ra)
    print(ra, "close", c)


if __name__ == "__main__":
    for ma in sys.argv[1:] or KE_HOACH:
        ve(ma, KE_HOACH[ma])
