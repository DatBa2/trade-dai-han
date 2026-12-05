"""Dựng lich_kinh_te_2027.csv từ bản gốc trong _goc/ (không gọi mạng). Cùng lược đồ / cách đặt su_kien, ky như 2026.

Script riêng (không sửa _xay_dung.py) để đầu ra 2026 giữ nguyên từng byte.
Chạy: python -X utf8 -I _xay_dung_2027.py (trong thư mục này).

Nguồn (NGUON.md mục 2027):
  FOMC : _goc/fomc_2027.html — trang lịch Fed (fomccalendars.htm).
  BEA  : _goc/bea_2027.html  — bea.gov/news/schedule/next-year (PCE, GDP).
  BLS  : tháng nào có _goc/bls_2027_MM_sched.html (lịch tháng của BLS như 2026, có JOLTS + giờ) thì lấy từ đó;
         tháng chưa có thì lấy NGÀY từ _goc/omb_pfei_2027.txt (= `pdftotext -layout omb_pfei_2027.pdf`, lịch OMB
         các chỉ báo kinh tế chính của liên bang 2027): có CPI, PPI, NFP, ECI; KHÔNG có JOLTS; không ghi giờ.
"""
import csv
import datetime
import re
from pathlib import Path
from zoneinfo import ZoneInfo

NAM = 2027
ET = ZoneInfo('America/New_York')
VN = ZoneInfo('Asia/Ho_Chi_Minh')
GOC = Path('_goc')
MON = {m: i for i, m in enumerate('January February March April May June July August September October November '
                                  'December'.split(), 1)}
FU = 'https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm'
BEA_URL = 'https://www.bea.gov/news/schedule/next-year'
BLS_URL = 'https://www.bls.gov/schedule/%d/%02d_sched.htm'
PFEI_URL = 'https://www.whitehouse.gov/wp-content/uploads/2026/10/FY2027-PFEI.pdf'
KIND = {'Consumer Price Index': 'CPI', 'Producer Price Index': 'PPI', 'Employment Situation': 'NFP',
        'Job Openings and Labor Turnover Survey': 'JOLTS', 'Employment Cost Index': 'khac'}
PFEI = {'The Employment Situation': 'NFP', 'Producer Price Indexes': 'PPI', 'Consumer Price Index': 'CPI',
        'Employment Cost Index': 'khac'}


def vn(d): return d.astimezone(VN).strftime('%Y-%m-%d %H:%M')
def et(d): return d.strftime('%Y-%m-%d %H:%M')


def mk(m, d, hhmm):
    h, mi = map(int, hhmm.split(':'))
    return datetime.datetime(NAM, m, d, h, mi, tzinfo=ET)


def hm12(s):
    m = re.match(r'(\d+):(\d\d) ([AP])M', s)
    return f'{int(m[1]) % 12 + (12 if m[3] == "P" else 0):02d}:{m[2]}'


def kyfmt(ref):
    ref = ref.strip()
    m = re.fullmatch(r'(\w+) (\d{4})', ref)
    if m and m[1] in MON:
        return f'Th{MON[m[1]]}/{m[2]}'
    m = re.fullmatch(r'(First|Second|Third|Fourth) Quarter (\d{4})', ref)
    if m:
        return 'Q%d/%s' % ({'First': 1, 'Second': 2, 'Third': 3, 'Fourth': 4}[m[1]], m[2])
    return ref


def bls_thang(p):
    """Lịch tháng BLS (bản gốc HTML) -> [(ngày, tên, kỳ, giờ)] của các ngày thuộc chính tháng đó. Như _xay_dung.py."""
    t = p.read_text(encoding='utf8', errors='ignore')
    t = t[t.find('Month View'):]
    s = re.sub(r'<[^>]+>', '|', t).replace('&nbsp;', '')
    s = re.sub(r'\s*\|[\s|]*', '|', s)
    toks = [x for x in s.split('|') if x.strip()]
    k = toks.index('Friday') + 1
    out, cur, st, prev = [], None, 'pre', 0
    while k < len(toks):
        x = toks[k]
        if re.fullmatch(r'\d{1,2}', x):
            cur = int(x)
            k += 1
            # ô lịch có cả ngày cuối tháng trước / đầu tháng sau: chỉ giữ đoạn 'in'
            if prev == 0:
                st = 'pre' if cur >= 20 else 'in'
            elif st == 'pre' and cur < prev:
                st = 'in'
            elif st == 'in' and cur < prev:
                st = 'post'
            prev = cur
            continue
        if k + 2 < len(toks) and re.fullmatch(r'\d{1,2}:\d\d [AP]M', toks[k + 2]):
            if st == 'in':
                out.append((cur, toks[k], toks[k + 1], toks[k + 2]))
            k += 3
            continue
        k += 1
    return out


def bls_rows():
    rows, nguon = [], {}
    txt = (GOC / 'omb_pfei_2027.txt').read_text(encoding='utf-8')
    assert 'PRINCIPAL FEDERAL ECONOMIC INDICATORS FOR 2027' in txt
    pfei = {}
    for line in txt.splitlines():
        m = re.fullmatch(r'\s*(.+?)\s{2,}((?:(?:\d{1,2}|--)\s+){11}(?:\d{1,2}|--))\s*', line)
        if m and m[1] in PFEI:
            assert m[1] not in pfei, m[1]
            pfei[m[1]] = m[2].split()
    assert set(pfei) == set(PFEI), sorted(pfei)
    for m in range(1, 13):
        p = GOC / f'bls_{NAM}_{m:02d}_sched.html'
        if p.exists():
            nguon[m] = p.name
            seen = set()
            for d, name, ref, tm in bls_thang(p):
                if name not in KIND or (name, ref, d) in seen:
                    continue
                seen.add((name, ref, d))
                dt = mk(m, d, hm12(tm))
                rows.append([KIND[name], et(dt), vn(dt), kyfmt(ref), BLS_URL % (NAM, m),
                             name if KIND[name] == 'khac' else ''])
            continue
        nguon[m] = 'omb_pfei_2027.txt'
        for ten, kind in PFEI.items():
            ngay = pfei[ten][m - 1]
            if ngay == '--':
                continue
            dt = mk(m, int(ngay), '08:30')
            if kind == 'khac':  # ECI theo quý: kỳ = quý liền trước tháng công bố
                ky = f'Q4/{NAM - 1}' if m <= 3 else f'Q{(m - 1) // 3}/{NAM}'
            else:  # PFEI: "Data are for previous month"
                ky = f'Th12/{NAM - 1}' if m == 1 else f'Th{m - 1}/{NAM}'
            rows.append([kind, et(dt), vn(dt), ky, PFEI_URL,
                         ('Employment Cost Index; ' if kind == 'khac' else '')
                         + 'Ngay theo lich OMB PFEI 2027; gio 08:30 ET theo thong le BLS (nguon khong ghi gio)'])
    return rows, nguon


def bea_rows():
    t = (GOC / 'bea_2027.html').read_text(encoding='utf8')
    s = re.sub(r'<(script|style).*?</\1>', '', t, flags=re.S)
    s = re.sub(r'<[^>]+>', '|', s)
    s = re.sub(r'[\s|]*\|[\s|]*', '|', s)
    s = s[s.find(f'Year {NAM}'):]
    s = s[:s.find(f'Year {NAM + 1}')] if f'Year {NAM + 1}' in s else s
    toks, rows, k = s.split('|'), [], 0
    while k < len(toks) - 4:
        mm = re.fullmatch(r'(\w+) (\d{1,2})', toks[k])
        if not (mm and mm[1] in MON and re.fullmatch(r'\d{1,2}:\d\d [AP]M', toks[k + 1])):
            k += 1
            continue
        title = toks[k + 4]
        dt = mk(MON[mm[1]], int(mm[2]), hm12(toks[k + 1]))
        k += 5
        if title.startswith('Personal Income and Outlays'):
            ref = title.split(', ', 1)[1]
            r = re.fullmatch(r'(\w+) and (\w+) (\d{4})', ref)
            ky = f'Th{MON[r[1]]}-{MON[r[2]]}/{r[3]}' if r else kyfmt(ref)
            rows.append(['PCE', et(dt), vn(dt), ky, BEA_URL, 'Personal Income and Outlays (gom PCE)'])
        elif title.startswith('GDP ('):
            est = re.match(r'GDP \((.*?)\)', title)[1]
            q = re.search(r'(\d)(?:st|nd|rd|th) Quarter(?: and Year)? (\d{4})', title)
            rows.append(['GDP', et(dt), vn(dt), f'Q{q[1]}/{q[2]}', BEA_URL, f'GDP {est}'])
    return rows


def fomc_rows():
    t = (GOC / 'fomc_2027.html').read_text(encoding='utf8')
    i = t.find(f'{NAM} FOMC Meetings')
    j = min(x for x in (t.find('panel-heading', i), t.find('Back to Top', i)) if x > 0)  # hết panel của năm NAM
    assert i > 0 and j > i
    rows, hop = [], []
    for khuc in t[i:j].split('fomc-meeting__month')[1:]:
        thang = re.search(r'<strong>([^<]+)</strong>', khuc)[1].strip()
        ngay = re.search(r'fomc-meeting__date[^>]*>([^<]+)<', khuc)[1].strip()
        md = re.fullmatch(r'(\d{1,2})-(\d{1,2})(\*?)', ngay)
        assert thang in MON and md, (thang, ngay)  # dạng khác (vd 'Apr/May', 'notation vote') thì sửa script
        m, d1, d2, sep = MON[thang], int(md[1]), int(md[2]), bool(md[3])
        sau = khuc.split(ngay, 1)[1]
        bb = re.search(r'Released (\w+) (\d{1,2}), (\d{4})', sau)
        # ghi chú chữ trần trên trang (vd 'Monetary Policy Strategy Meeting'), khác các link thông cáo / biên bản
        nhan = '; '.join(re.sub(r'\s+', ' ', x).strip() for x in re.findall(r'<p>(.*?)</p>', sau, flags=re.S)
                         if '<' not in x and not x.strip().startswith('Note:'))
        hop.append((m, d1, d2, sep, nhan, bb))
    for m, d1, d2, sep, nhan, bb in hop:
        ky = f'{d1}-{d2}/{m:02d}'
        luu_y = (f"; trang Fed ghi them '{nhan}' - chua ro co quyet dinh lai suat hay khong, kiem lai truoc ky hop"
                 if nhan else '')
        dt = mk(m, d2, '14:00')
        rows.append(['FOMC', et(dt), vn(dt), 'Hop ' + ky, FU,
                     'Quyet dinh lai suat 14:00 ET' + (' (kem SEP/dot plot)' if sep else '') + luu_y])
        dt2 = mk(m, d2, '14:30')
        rows.append(['khac', et(dt2), vn(dt2), 'Hop bao FOMC ' + ky, FU, 'Hop bao Chu tich Fed 14:30 ET' + luu_y])
        if bb and int(bb[3]) == NAM:
            dtm = mk(MON[bb[1]], int(bb[2]), '14:00')
            rows.append(['khac', et(dtm), vn(dtm), 'Bien ban FOMC ' + ky, FU,
                         'Ngay cong bo theo trang Fed; gio 14:00 ET theo thong le (chua xac minh)'])
    return rows, hop


def main():
    bls, nguon_bls = bls_rows()
    fomc, hop = fomc_rows()
    rows = bls + bea_rows() + fomc
    rows.sort(key=lambda r: (r[1], r[0]))
    with open(f'lich_kinh_te_{NAM}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['su_kien', 'ngay_gio_et', 'ngay_gio_vn', 'ky', 'nguon_url', 'ghi_chu'])
        w.writerows(rows)
    dem = {}
    for r in rows:
        k = r[0] if r[0] != 'khac' else 'ECI' if r[5].startswith('Employment Cost') else r[3].rsplit(' ', 1)[0]
        dem[k] = dem.get(k, 0) + 1
    print(f'lich_kinh_te_{NAM}.csv: {len(rows)} su kien', dict(sorted(dem.items())))
    print('BLS theo thang:', nguon_bls)
    print('FOMC:', [(f'{d1}-{d2}/{m:02d}', sep, nhan) for m, d1, d2, sep, nhan, _ in hop])


if __name__ == '__main__':
    main()
