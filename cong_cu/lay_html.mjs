// Lưu HTML của một trang bằng Chrome thật (cổng 9333, hồ sơ của bot_v5/chup_ngoai.py) — cho trang chặn curl / script nhưng
// mở bằng trình duyệt thì bình thường (vd lịch bls.gov trả 403 cho curl). Chrome chưa mở: chạy bot_v5/chup_ngoai.py trước.
// Cách dùng: node cong_cu/lay_html.mjs <url> <file.html> [chờ_ms=7000]
const [url, ra, cho = 7000] = process.argv.slice(2);
const fs = await import('node:fs');
const tab = await (await fetch('http://127.0.0.1:9333/json/new?about:blank', { method: 'PUT' })).json();
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const doi = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && doi.has(m.id)) { doi.get(m.id)(m); doi.delete(m.id); } });
const goi = (method, params = {}) => new Promise(r => { const i = ++id; doi.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await goi('Page.enable');
await goi('Page.navigate', { url });
await new Promise(r => setTimeout(r, +cho));
const kq = await goi('Runtime.evaluate', { returnByValue: true, expression: 'document.documentElement.outerHTML' });
fs.writeFileSync(ra, kq.result.result.value || '');
await fetch(`http://127.0.0.1:9333/json/close/${tab.id}`);
console.log((kq.result.result.value || '').length);
ws.close();
