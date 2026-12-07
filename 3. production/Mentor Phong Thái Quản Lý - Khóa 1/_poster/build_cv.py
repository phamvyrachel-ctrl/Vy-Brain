"""Dựng CV Mentor A4 (1 trang) từ HTML: xuất PDF và PNG bằng Chrome headless.
Chạy: python -I build_cv.py
Màu: 6 màu nhân hiệu của Vy. Nội dung nghề nghiệp lấy từ CV cũ của Vy, đối chiếu wiki; các số liệu còn lệch giữa nguồn
(số tháng Gold, năm sách, chức danh Viba) được ghi theo cách không lộ con số.
"""
import base64, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TMP = r"C:/Users/Dell/AppData/Local/Temp/claude/E--Rachel-Vy-Pham--s-Brain/5059c56e-9118-420f-86c2-fbb00eebe8f4/scratchpad"
CHROME = r"C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
b64 = lambda p: base64.b64encode(open(os.path.join(HERE, p), 'rb').read()).decode()
logo, photo = b64("logo_tree_rvp.png"), b64("vy_poster.jpg")

html = f'''<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Be+Vietnam+Pro:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@page{{size:210mm 297mm;margin:0}}
:root{{--navy:#004369;--green:#4F6F63;--orange:#F28C38;--gold:#C8A45C;--beige:#E6D3A3;--cream:#F4EFE6}}
*{{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
html,body{{width:794px;height:1123px;background:var(--cream)}}
body{{font-family:'Be Vietnam Pro',sans-serif;color:var(--navy);position:relative;overflow:hidden;font-size:11.5px;line-height:1.5}}
.head{{display:flex;gap:22px;align-items:center;padding:24px 44px 0}}
.logo{{width:116px;flex:none}}
.hm{{flex:1}}
.eyebrow{{font-size:11px;letter-spacing:.22em;font-weight:600;color:var(--green)}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:52px;line-height:1;margin:4px 0 6px;color:var(--navy)}}
.tl{{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:22px;color:var(--gold)}}
.ph{{width:132px;flex:none}}
.ph img{{width:132px;height:172px;object-fit:cover;border-radius:75px 75px 14px 14px;border:3px solid var(--gold);display:block}}
.rule{{display:flex;align-items:center;gap:12px;margin:14px 44px 12px}}
.rule span{{flex:1;height:1.5px;background:var(--gold)}} .rule b{{width:9px;height:9px;background:var(--gold);transform:rotate(45deg)}}
.pad{{padding:0 44px}}
h2{{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:21px;color:var(--navy);margin-bottom:4px}}
.about p{{font-size:12px;line-height:1.55;margin-bottom:6px}}
.quote{{margin-top:6px;padding:7px 12px;background:var(--beige);border-radius:12px;font-size:12px;font-weight:500}}
.quote i{{font-family:'Cormorant Garamond',serif;font-size:16px;font-weight:600}}
.areas{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:6px}}
.area{{border:1.5px solid var(--gold);border-radius:12px;padding:8px 8px 8px;background:var(--cream)}}
.area b{{display:block;font-family:'Cormorant Garamond',serif;font-size:15px;color:var(--navy);line-height:1.15;margin-bottom:3px}}
.area span{{font-size:9.8px;line-height:1.35;color:var(--green);display:block}}
.sec{{margin-top:14px}}
.path{{display:flex;justify-content:space-between;margin-top:6px}}
.st{{width:19%;text-align:center}}
.st div{{width:34px;height:34px;border-radius:50%;border:2px solid var(--gold);font-family:'Cormorant Garamond',serif;font-weight:700;font-size:19px;line-height:30px;margin:0 auto 4px;background:var(--cream)}}
.st.o div{{border-color:var(--orange);color:var(--orange)}}
.st span{{font-size:10px;font-weight:600;color:var(--green);line-height:1.25;display:block}}
.cols{{display:flex;gap:26px;margin-top:16px}}
.col{{flex:1}}
.col h2{{font-size:21px;border-bottom:1.5px solid var(--gold);padding-bottom:3px;margin-bottom:7px}}
.it{{margin-bottom:6px;font-size:11px;line-height:1.38}}
.it b{{color:var(--navy);font-weight:600}} .it span{{color:var(--green)}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:78px;background:var(--navy);color:var(--cream);padding:14px 44px 0;display:flex;justify-content:space-between;align-items:center}}
.foot .n{{font-family:'Cormorant Garamond',serif;font-size:26px;font-weight:600;line-height:1}}
.foot .s{{font-size:10.5px;letter-spacing:.14em;color:var(--beige);margin-top:5px}}
.foot .c{{text-align:right;font-size:12px;line-height:1.5}} .foot .c b{{color:var(--orange);font-weight:600}}
</style></head><body>
<div class="head">
 <img class="logo" src="data:image/png;base64,{logo}">
 <div class="hm">
  <div class="eyebrow">MENTOR PHONG THÁI QUẢN LÝ</div>
  <h1>Rachel Vy Pham</h1>
  <div class="tl">Chọn đúng mảnh đất, gieo đúng hạt mầm</div>
 </div>
 <div class="ph"><img src="data:image/jpeg;base64,{photo}"></div>
</div>
<div class="rule"><span></span><b></b><span></span></div>

<div class="pad about">
 <h2>Về Vy</h2>
 <p>Hơn 10 năm quản lý kinh doanh và phát triển đội nhóm, từ tư vấn bán hàng qua điện thoại. Năm 25 tuổi Vy nhận đội đầu tiên (15 người), tháng 4/2017 đứng nhất danh sách trưởng nhóm, năm 2019 đào tạo thêm 8 trưởng nhóm mới từ chính đội của mình. Từng trực tiếp quản lý hơn 60 nhân sự, hiện dẫn dắt 10 team kinh doanh (khoảng 80 người).</p>
 <p>Vy đi lên bằng cách phát triển người bên cạnh trước, con số đi theo. Từng là người "cái gì cũng sợ", Vy hiểu những rào cản vô hình khiến người giỏi không thấy tiềm năng của mình và sức ảnh hưởng của mình lên đội nhóm. Vy đồng hành 1-1 bằng chính tình huống thật của bạn.</p>
 <div class="quote"><i>Những người từng làm việc cùng Vy nhắc nhiều nhất:</i> Vy luôn tìm ra điều đắt giá nơi họ, điều mà có khi chính họ cũng chưa nhìn ra.</div>
</div>

<div class="pad sec">
 <h2>Vy đồng hành cùng bạn ở</h2>
 <div class="areas">
  <div class="area"><b>Phong thái và hiện diện</b><span>Vào phòng họp, cách nói, giữ vững khi áp lực.</span></div>
  <div class="area"><b>Dẫn dắt bằng câu hỏi</b><span>Giúp người khác tự tìm ra giải pháp.</span></div>
  <div class="area"><b>Giao việc và đối thoại khó</b><span>Thôi ôm việc, phản hồi thẳng mà tử tế.</span></div>
  <div class="area"><b>Quản chính mình, quản lý lên</b><span>Năng lượng, ranh giới, làm việc với sếp.</span></div>
  <div class="area"><b>Nuôi người kế cận</b><span>Leader tạo ra leader, nhân rộng cách làm.</span></div>
 </div>
</div>

<div class="pad sec">
 <h2>Lộ trình mentoring: 5 buổi và 14 ngày thực hành</h2>
 <div class="path">
  <div class="st"><div>1</div><span>Soi gương<br>vai trò, điểm mù</span></div>
  <div class="st"><div>2</div><span>Hiện diện<br>và giao tiếp</span></div>
  <div class="st"><div>3</div><span>Dẫn người<br>giao việc, coaching</span></div>
  <div class="st"><div>4</div><span>Quản chính mình<br>và quản lý lên, ngang</span></div>
  <div class="st o"><div>5</div><span>Tích hợp<br>kế hoạch 14 ngày</span></div>
 </div>
</div>

<div class="pad cols">
 <div class="col">
  <h2>Hành trình nghề nghiệp</h2>
  <div class="it"><b>Leader, Supervisor</b> · Prudential và Shinhan Finance (8 năm)<br><span>Đội nhóm từ 15 lên hơn 60 nhân sự</span></div>
  <div class="it"><b>Area Sales Manager</b> · Movi (2020 đến 2021)</div>
  <div class="it"><b>Project Manager</b> · Elite BPO (2022)</div>
  <div class="it"><b>Giám đốc Kinh doanh Toàn quốc</b> · Khoáng tươi Viba (2020 đến nay)<br><span>Dẫn dắt 10 team kinh doanh, khoảng 80 người</span></div>
  <div class="it"><b>Co-founder, Giám đốc Kinh doanh</b> · Siêu thị Vietwise</div>
  <div class="it"><b>Sáng lập</b> · Cộng đồng Đánh Thức Tiềm Năng Phụ Nữ Hạnh Phúc</div>
 </div>
 <div class="col">
  <h2>Ghi nhận và đào tạo</h2>
  <div class="it"><b>Best Team Leader</b> · Top 1 (04/2017)</div>
  <div class="it"><b>New Shining Star</b> · Công đoàn Shinhan Finance 2018</div>
  <div class="it"><b>Tổng Phân Phối Gold</b> · Khoáng tươi Viba (2022)</div>
  <div class="it"><b>Cover story</b> · Tạp chí Sống Có Hiếu số 02, Siêu thị Vietwise (2026)</div>
  <div class="it"><b>Selected Coach</b> · Viba Camp 2022</div>
  <div class="it"><b>NLP Practitioner</b> · American Board of NLP (2022)</div>
  <div class="it"><b>Train The Trainer</b> · Mimax (2019) · <b>Instructional Design</b> · Learn Smart (2019)</div>
  <div class="it"><b>Base Management Skills</b> · G&amp;H (2017) · <b>Problem Solving &amp; Decision Making</b> · Dale Carnegie (2017)</div>
  <div class="it"><b>Ban tổ chức và giảng viên</b> · Nghề Tay Trái (2022) · Nhân vật truyền cảm hứng trong sách "Thanh Xuân Tỉnh Thức"</div>
 </div>
</div>

<div class="foot">
 <div><div class="n">Rachel Vy Pham</div><div class="s">KHAI MỞ TIỀM NĂNG · KIẾN TẠO GIÁ TRỊ · SỐNG TỰ DO</div></div>
 <div class="c"><b>Zalo</b> 0937 571 117<br>phamvy.rachel@gmail.com</div>
</div>
</body></html>'''
open(TMP + "/cv.html", "w", encoding="utf-8").write(html)
pdf = os.path.join(ROOT, "CV Mentor Phong Thai Quan Ly - A4.pdf")
png = os.path.join(ROOT, "CV Mentor Phong Thai Quan Ly - A4.png")
base = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=15000"]
subprocess.run(base + ["--no-pdf-header-footer", f"--print-to-pdf={pdf}", f"file:///{TMP}/cv.html"], check=True, capture_output=True)
subprocess.run(base + ["--window-size=794,1123", "--force-device-scale-factor=2", f"--screenshot={png}", f"file:///{TMP}/cv.html"], check=True, capture_output=True)
print(os.path.basename(pdf), os.path.getsize(pdf), os.path.basename(png), os.path.getsize(png))
