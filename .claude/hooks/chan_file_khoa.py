#!/usr/bin/env python3
"""PreToolUse (Edit / Write / NotebookEdit): chặn sửa file bị khoá sha256 — sửa một byte là kết quả đo cũ mất hiệu lực.

Danh sách = mục "File khoá sha256" trong CLAUDE.md. Cần đổi thật thì báo user, làm bản mới (file khác tên), không sửa đè.
Hook chỉ chặn công cụ sửa file; lệnh shell (sed, python ghi file…) không qua đây → vẫn phải tự giữ luật.
"""
import fnmatch, json, os, sys

KHOA = ["cong_cu/chi_bao.py", "cong_cu/trendline.py", "cong_cu/cham_dich.py", "cong_cu/dieu_kien.py",
        "hoc_v5/KHOA_NHAN.md", "hoc_v5/nhan/*", "hoc_v5/giu_lat/LUAT_KHOA.md", "hoc_v5/giu_lat/dac_trung.py",
        "hoc_v5/giu_lat/phan_tich.py", "hoc_v5/*/KHOA_THIET_KE.md", "thi/dap_an_v2/nhan/*"]

try:
    du_lieu = json.load(sys.stdin)
except ValueError:  # đầu vào hỏng thì không chặn nhầm mọi lần sửa file
    sys.exit(0)
duong = (du_lieu.get("tool_input") or {}).get("file_path") or (du_lieu.get("tool_input") or {}).get("notebook_path") or ""
goc = os.environ.get("CLAUDE_PROJECT_DIR") or du_lieu.get("cwd") or os.getcwd()
try:
    tuong_doi = os.path.relpath(os.path.abspath(duong), os.path.abspath(goc)).replace("\\", "/")
except ValueError:  # khác ổ đĩa → không thuộc repo
    tuong_doi = ""
if duong and any(fnmatch.fnmatch(tuong_doi.lower(), m.lower()) for m in KHOA):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny",
        "permissionDecisionReason": f"{tuong_doi} là file KHOÁ sha256 (CLAUDE.md, mục Bất biến): không sửa, kể cả comment. "
                                    "Cần đổi thì báo user và làm bản mới khác tên."}}, ensure_ascii=False))
