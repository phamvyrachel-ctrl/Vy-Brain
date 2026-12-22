"""Dựng poster Khóa 1 (1080x1350) từ HTML rồi chụp bằng Chrome headless.
Chạy: python -I build_poster.py   (cần pillow và qrcode không cần; chỉ dùng ảnh có sẵn trong thư mục)
Nếu có file _poster/vy.jpg (hoặc vy.png) thì poster có ảnh Vy; không có thì dùng bản chữ.
"""
import base64, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TMP = r"C:/Users/Dell/AppData/Local/Temp/claude/E--Rachel-Vy-Pham--s-Brain/5059c56e-9118-420f-86c2-fbb00eebe8f4/scratchpad"
CHROME = r"C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
logo = b64(os.path.join(HERE, "logo_tree_rvp.png"))
qr = b64(os.path.join(ROOT, "QR Form dang ky - Khoa 1.png"))
photo = None
for n in ("vy_poster.jpg", "vy.jpg", "vy.jpeg", "vy.png"):
    if os.path.exists(os.path.join(HERE, n)):
        photo = ("image/png" if n.endswith("png") else "image/jpeg", b64(os.path.join(HERE, n))); break

if len(sys.argv) > 1 and sys.argv[1] == "nophoto":
    photo = None
if photo:
    mid = f'''<div class="cols">
  <div class="left">
   <h3>Bạn có đang như thế này?</h3>
   <ul><li>Giỏi việc nhưng làm quản lý thấy mệt, giao việc không ai làm bằng mình.</li>
   <li>Đội nhóm nghe bạn nhưng chưa thật sự theo bạn.</li>
   <li>Biết mình còn tiềm năng nhưng chưa rõ đặt ở đâu.</li></ul>
   <div class="diff"><b>1 kèm 1</b> · bám đúng tình huống thật · <b>hỏi tới đâu, đáp tới đó</b></div>
  </div>
  <div class="ph"><img src="data:{photo[0]};base64,{photo[1]}"></div>
 </div>'''
else:
    mid = '''<div class="cols">
  <div class="left" style="flex:1.15">
   <h3>Bạn có đang như thế này?</h3>
   <ul><li>Giỏi việc nhưng làm quản lý thấy mệt, giao việc không ai làm bằng mình.</li>
   <li>Đội nhóm nghe bạn nhưng chưa thật sự theo bạn.</li>
   <li>Biết mình còn tiềm năng nhưng chưa rõ đặt ở đâu.</li></ul>
  </div>
  <div class="card2"><h3>Khóa này khác</h3>
   <p><b>1 kèm 1</b>, bám đúng tình huống thật của bạn.</p>
   <p>Không lý thuyết. <b>Hỏi tới đâu, đáp tới đó.</b></p>
   <p>Có bài thực hành và đồng hành giữa các buổi.</p></div>
 </div>'''

html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--navy:#004369;--green:#4F6F63;--orange:#F28C38;--gold:#C8A45C;--beige:#E6D3A3;--cream:#F4EFE6}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;background:var(--cream);font-family:'Be Vietnam Pro',sans-serif;color:var(--navy);overflow:hidden;position:relative}}
.pad{{padding:36px 72px 0}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.logo{{width:196px;height:auto;margin-left:-8px}}
.tag{{background:var(--navy);color:var(--cream);font-weight:600;font-size:24px;letter-spacing:.14em;padding:16px 30px;border-radius:40px}}
.tag i{{display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--orange);margin:0 14px 2px}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:92px;line-height:1.0;margin-top:0;letter-spacing:-.01em}}
h1 em{{color:var(--orange);font-style:italic}}
.rule{{display:flex;align-items:center;gap:16px;margin:24px 0 18px}}
.rule span{{flex:1;height:2px;background:var(--gold)}}
.rule b{{width:14px;height:14px;background:var(--gold);transform:rotate(45deg)}}
.sub{{font-size:29px;color:var(--green);font-weight:500}}
.cols{{display:flex;gap:34px;margin-top:32px;align-items:stretch}}
.left{{flex:1}}
h3{{font-family:'Cormorant Garamond',serif;font-size:42px;font-weight:700;color:var(--navy);margin-bottom:12px}}
ul{{list-style:none}}
li{{font-size:27px;line-height:1.36;padding-left:34px;position:relative;margin-bottom:10px}}
li:before{{content:"";position:absolute;left:0;top:11px;width:13px;height:13px;background:var(--gold);transform:rotate(45deg)}}
.diff{{margin-top:18px;background:var(--beige);border-radius:20px;padding:20px 26px;font-size:26px;line-height:1.4;font-weight:500}}
.diff b{{font-weight:700}}
.ph{{width:300px;flex:none}}
.ph img{{width:300px;height:392px;object-fit:cover;object-position:50% 50%;border-radius:150px 150px 24px 24px;border:5px solid var(--gold);display:block}}
.card2{{flex:.9;background:var(--beige);border-radius:26px;padding:26px 30px}}
.card2 h3{{font-size:38px;margin-bottom:8px}}
.card2 p{{font-size:26px;line-height:1.4;font-weight:500;margin-bottom:8px}}
.card2 b{{font-weight:700}}
.steps{{display:flex;justify-content:space-between;align-items:center;margin-top:36px;padding:20px 0;border-top:2px solid var(--gold);border-bottom:2px solid var(--gold);font-size:23px;font-weight:600;color:var(--green)}}
.steps i{{width:9px;height:9px;background:var(--gold);transform:rotate(45deg);display:block}}
.bottom{{position:absolute;left:0;right:0;bottom:0;height:318px;background:var(--navy);color:var(--cream);padding:30px 72px 0;display:flex;justify-content:space-between}}
.bl{{width:640px}}
.name{{font-family:'Cormorant Garamond',serif;font-size:58px;font-weight:600;line-height:1}}
.role{{font-size:21px;letter-spacing:.2em;margin:10px 0 24px;font-weight:500}}
.tl{{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:36px;color:var(--gold);margin:8px 0 22px;line-height:1.1}}
.role .o{{color:var(--orange)}}
.cta{{font-size:29px;font-weight:600;line-height:1.3}}
.cta2{{font-size:23px;margin-top:12px;line-height:1.5;color:var(--beige);font-weight:400}}
.cta2 b{{color:var(--orange);font-weight:600}}
.qrbox{{width:240px;text-align:center}}
.qrbox img{{width:240px;height:240px;border-radius:16px;display:block;border:6px solid var(--cream)}}
.qrbox span{{display:block;margin-top:12px;font-size:22px;font-weight:600;color:var(--cream)}}
</style></head><body>
<div class="pad">
 <div class="top"><img class="logo" src="data:image/png;base64,{logo}"><div class="tag">KHÓA 1<i></i>CHỈ 5 SUẤT</div></div>
 <h1>Bạn đang ảnh hưởng đội nhóm <em>nhiều hơn bạn nghĩ.</em></h1>
 <div class="rule"><span></span><b></b><span></span></div>
 <div class="sub">Mentor 1-1 Phong Thái Quản Lý · 5 buổi · học online</div>
 {mid}
 <div class="steps"><span>Soi gương</span><i></i><span>Hiện diện</span><i></i><span>Dẫn người</span><i></i><span>Quản chính mình</span><i></i><span>Tích hợp</span></div>
</div>
<div class="bottom">
 <div class="bl">
  <div class="name">Rachel Vy Pham</div>
  <div class="tl">Chọn đúng mảnh đất - gieo đúng hạt mầm</div>
  <div class="cta">Khóa có phí. Thông tin chi tiết trong form đăng ký.</div>
  <div class="cta2">Quét mã QR hoặc nhắn Vy chữ <b>PHONGTHAI</b><br>Zalo [số Zalo của Vy]</div>
 </div>
 <div class="qrbox"><img src="data:image/png;base64,{qr}"><span>Quét để đăng ký</span></div>
</div>
</body></html>'''
if photo:
    html = html.replace("</style>", ".logo{width:176px}h1{font-size:84px}.ph{width:280px}.ph img{width:280px;height:350px}.diff{font-size:24px;padding:16px 22px}.steps{margin-top:24px;padding:16px 0}.cols{margin-top:22px}.rule{margin:18px 0 14px}</style>")
open(TMP + "/poster.html", "w", encoding="utf-8").write(html)
out = os.path.join(ROOT, "Poster Khoa 1 - Mentor Phong Thai Quan Ly" + (" (co anh)" if photo else "") + ".png")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1350",
                "--virtual-time-budget=15000", f"--screenshot={out}", f"file:///{TMP}/poster.html"],
               check=True, capture_output=True)
print(os.path.basename(out), os.path.getsize(out))
