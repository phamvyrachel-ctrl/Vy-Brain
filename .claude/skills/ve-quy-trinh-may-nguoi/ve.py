#!/usr/bin/env python3
"""Vẽ sơ đồ "máy làm, người làm, nơi lưu" từ một tệp JSON.

Dùng: python3 ve.py so-do/<ten>.json <thư mục ra>
Ra 3 tệp: <ten>.html (đăng artifact), <ten>.svg, <ten>.png.
Cần node có playwright. Phông Nunito tự tải từ npm lần đầu.
"""
import base64, html, json, subprocess, sys, tempfile
from pathlib import Path

RONG, GIUA, LE = 1054, 527, 30
# nền, viền, chữ tiêu đề, chữ phụ, bo góc, độ rộng khi đứng một mình
LOAI = {
    "may": ("#E1F4EE", "#0F6E56", "#054D3B", "#0F6E56", 16, 713),
    "nguoi": ("#FAEEDA", "#85530F", "#5A3305", "#85530F", 50, 620),
    "luu": ("#EEEDFD", "#534AB7", "#3C3489", "#534AB7", 16, 620),
    "xam": ("#F0F0F0", "#5F5E5A", "#3F3F3D", "#5F5E5A", 16, 620),
}
CHU = {
    "latin-ext": "U+0100-02BA,U+1E00-1E9F",
    "vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB",
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+2122",
}


def phong():
    kho = Path.home() / ".cache/ve-quy-trinh-font"
    tep = kho / "package/files"
    if not tep.exists():
        kho.mkdir(parents=True, exist_ok=True)
        ten = subprocess.run(["npm", "pack", "--silent", "@fontsource/nunito@5"], cwd=kho, check=True,
                             capture_output=True, text=True).stdout.split()[-1]
        subprocess.run(["tar", "xzf", ten], cwd=kho, check=True)
    ra = ""
    for dam in (400, 700):
        for bo, dai in CHU.items():
            b = base64.b64encode((tep / f"nunito-{bo}-{dam}-normal.woff2").read_bytes()).decode()
            ra += f"@font-face{{font-family:Nunito;font-weight:{dam};src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{dai}}}"
    return ra


def ve(d):
    o, y = [], 74

    def chu(lop, x, yy, s, mau, rong, them=""):
        o.append(f'<text class="{lop}" data-w="{rong:.0f}" x="{x:.0f}" y="{yy:.0f}" fill="{mau}"{them}>{html.escape(s)}</text>')

    def duong(p, mui=True):
        o.append(f'<path d="{p}" fill="none" stroke="#888" stroke-width="2.4"' + (' marker-end="url(#mui)"' if mui else "") + "/>")

    def o_chu(b, x, w, h):
        nen, vien, dam, nhat, bo, _ = LOAI[b["loai"]]
        phu = b.get("phu", [])
        o.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{min(bo, h / 2)}" fill="{nen}" stroke="{vien}" stroke-width="1.5"/>')
        y0 = y + (h - (33 + 24 * (len(phu) - 1) if phu else 0)) / 2 + 7
        chu("t", x + w / 2, y0, b["ten"], dam, w - 36)
        for i, s in enumerate(phu):
            chu("s", x + w / 2, y0 + 33 + 24 * i, s, nhat, w - 36)

    x = LE
    for k, ten in zip(("may", "nguoi", "luu"), d["chu_giai"]):
        o.append(f'<rect x="{x}" y="18" width="25" height="25" rx="7" fill="{LOAI[k][0]}" stroke="{LOAI[k][1]}" stroke-width="1.5"/>')
        o.append(f'<text class="s" style="text-anchor:start;font-size:19px" x="{x + 37}" y="37" fill="#5F5E5A">{html.escape(ten)}</text>')
        x += 72 + 10 * len(ten)

    truoc = None
    for hang in d["hang"]:
        n = len(hang)
        w = hang[0].get("rong", LOAI[hang[0]["loai"]][5]) if n == 1 else (RONG - 2 * LE - 30 * (n - 1)) / n
        xs = [GIUA - w / 2] if n == 1 else [LE + i * (w + 30) for i in range(n)]
        tam = [a + w / 2 for a in xs]
        if truoc:
            if len(truoc) == n == 1:
                duong(f"M{GIUA} {y}V{y + 42}")
                y += 43
            else:
                if len(truoc) > 1:  # gộp các nhánh về giữa
                    duong(f"M{truoc[0]:.0f} {y}V{y + 25}H{truoc[-1]:.0f}V{y}", False)
                    for c in truoc[1:-1]:
                        duong(f"M{c:.0f} {y}V{y + 25}", False)
                    y += 25
                if n == 1:
                    duong(f"M{GIUA} {y}V{y + 35}")
                    y += 36
                else:  # tách ra các nhánh
                    duong(f"M{GIUA} {y}V{y + 22}", False)
                    for c in tam:
                        duong(f"M{GIUA} {y + 22}H{c:.0f}V{y + 60}" if abs(c - GIUA) > 1 else f"M{GIUA} {y + 22}V{y + 60}")
                    y += 61
        h = max(64 + 24 * len(b.get("phu", [])) for b in hang) + (10 if n > 1 else 0)
        for b, a in zip(hang, xs):
            o_chu(b, a, w, h)
        y += h
        truoc = tam

    y += 31
    h = 34 + 28 * len(d["chan"])
    o.append(f'<rect x="{LE}" y="{y}" width="{RONG - 2 * LE}" height="{h}" rx="16" fill="#F0F0F0" stroke="#5F5E5A" stroke-width="1.5"/>')
    for i, s in enumerate(d["chan"]):
        chu("s", GIUA, y + 37 + 28 * i, s, "#3F3F3D", RONG - 96, ' style="font-size:19px"')
    cao = y + h + 30
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {RONG} {cao}" width="{RONG}" height="{cao}" role="img" aria-label="{html.escape(d["ten"])}">'
            f"<defs><style>{phong()}text{{font-family:Nunito,sans-serif;text-anchor:middle}}.t{{font-weight:700;font-size:22px}}.s{{font-size:17.5px}}</style>"
            '<marker id="mui" viewBox="0 0 14 14" refX="11" refY="7" markerWidth="14" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto">'
            '<path d="M1 1.5L11 7L1 12.5" fill="none" stroke="#888" stroke-width="2.4"/></marker></defs>'
            f'<rect width="{RONG}" height="{cao}" fill="#fff"/>' + "".join(o) + "</svg>")


def trang(d, svg):
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d["ten"])}</title>
<meta name="claude:search" content="{e(d["mo_ta"])}">
<style>
:root{{color-scheme:light}}*{{box-sizing:border-box}}
body{{margin:0;background:#fff;color:#3F3F3D;font:16px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}}
header,footer{{max-width:1054px;margin:0 auto;padding:24px 30px}}
h1{{font-size:32px;line-height:1.1;margin:0;color:#054D3B}}
p{{margin:6px 0;max-width:70ch}}
.khung{{overflow-x:auto}}.khung svg{{display:block;margin:0 auto;width:100%;min-width:720px;max-width:1054px;height:auto}}
@media(max-width:600px){{header,footer{{padding:20px 16px}}}}
</style></head><body>
<header><h1>{e(d["ten"])}</h1></header>
<div class="khung" tabindex="0" role="region" aria-label="Sơ đồ, kéo ngang để xem hết">{svg}</div>
<footer><p>Cập nhật ngày {e(d["cap_nhat"])}. Nguồn: {e(d["nguon"])}.</p>
<p>Muốn sửa, nhắn Claude: “{e(d["cach_sua"])}”. Claude sửa ngay trên trang này, link giữ nguyên.</p></footer>
<script>{{const k=document.querySelector('.khung');k.scrollLeft=(k.scrollWidth-k.clientWidth)/2}}</script>
</body></html>
"""


CHUP = """const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({deviceScaleFactor:2.5,viewport:{width:1054,height:1000}});
await p.setContent('<body style="margin:0">'+fs.readFileSync(process.argv[2],'utf8').replace('<svg ','<svg style="display:block" '));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const t=await p.evaluate(()=>[...document.querySelectorAll('text[data-w]')].filter(t=>t.getBBox().width>+t.dataset.w).map(t=>t.textContent));
await p.locator('svg').screenshot({path:process.argv[3]});await b.close();
if(t.length){console.error('CHỮ TRÀN Ô, rút ngắn lại:\\n'+t.join('\\n'));process.exit(1)}})()"""


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    vao, ra = Path(sys.argv[1]), Path(sys.argv[2])
    d = json.loads(vao.read_text(encoding="utf-8"))
    ra.mkdir(parents=True, exist_ok=True)
    goc = ra / vao.stem
    svg = ve(d)
    goc.with_suffix(".svg").write_text(svg, encoding="utf-8")
    goc.with_suffix(".html").write_text(trang(d, svg), encoding="utf-8")
    with tempfile.TemporaryDirectory() as tam:
        js = Path(tam) / "chup.js"
        js.write_text(CHUP, encoding="utf-8")
        kq = subprocess.run(["node", str(js), str(goc.with_suffix(".svg")), str(goc.with_suffix(".png"))])
    if kq.returncode:
        sys.exit(kq.returncode)
    print("Đã vẽ:", *(str(goc.with_suffix(s)) for s in (".html", ".svg", ".png")))


main()
