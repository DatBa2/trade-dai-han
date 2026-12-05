# Repository Guidelines

The up-to-date guide for any coding agent is [`CLAUDE.md`](CLAUDE.md) (Vietnamese): project goal, architecture, commands,
invariants and locked files. Read it first; this file only repeats what an agent must not get wrong.

- Windows, Python 3.11 standard library only. Always run `python -X utf8 <script>` from the repository root.
- No look-ahead: every data source is cut at candles CLOSED at or before T. After touching `bot_v5/nen.py`,
  `bot_v5/ngu_canh.py` or `bot_v5/so_tay_den.py`, both `bot_v5/kiem_tra_ngu_canh.py` and `bot_v5/kiem_tra_so_tay_den.py`
  must print `KẾT QUẢ: PASS hết`.
- Hash-locked files are never edited, not even comments: `cong_cu/chi_bao.py`, `cong_cu/trendline.py`, `cong_cu/cham_dich.py`,
  `cong_cu/dieu_kien.py`, `hoc_v5/KHOA_NHAN.md`, `hoc_v5/giu_lat/` (`LUAT_KHOA.md`, `dac_trung.py`, `phan_tich.py`),
  `thi/dap_an_v2/nhan/`, every `hoc_v5/*/KHOA_THIET_KE.md`.
- Rule files (`bot_v5/NHAP_VAI.md`, `bot_v5/MAU_TRA_LOI.md`, the notebooks) change only on the owner's request, with a
  source in the analyst's own words or measured behaviour; every change is logged in `bot_v5/NHAT_KY_SUA.md`.
- Transcript collection (`cong_cu/lay_transcript.py`): keep the 60-second YouTube spacing, stop when blocked, Whisper
  always with `--vad`; never touch `transcripts/_cu/`, raw subtitles or the `transcripts/danh_sach.tsv` schema.
- Commits: short imperative English subject; code and bulk data imports in separate commits; commit or push only when
  the owner asks.
