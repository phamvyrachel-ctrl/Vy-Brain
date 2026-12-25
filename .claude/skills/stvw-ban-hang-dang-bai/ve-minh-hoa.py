# Vẽ hình minh họa cho bài không có ảnh thật hợp ý, khổ 928x904, đặt vào khung của kiểu "noi".
# Dùng: python3 ve-minh-hoa.py <thư mục ra>. Sau đó mở SVG bằng Playwright có nạp phông Be Vietnam Pro rồi chụp PNG.
# Tám hình dưới đây là của lô 26/12/2026 đến 03/01/2027, làm mẫu để vẽ hình mới.
import os,sys
RA=sys.argv[1] if len(sys.argv)>1 else '.'
N,C,V,K,X='#004369','#F28C38','#F7C66B','#FFF8EC','#5F8F6B'
DA,TOC='#F6C9A4','#3A2A26'
F="font-family='Be Vietnam Pro, DejaVu Sans' font-weight='800'"
def r(x,y,w,h,f,rx=0,o=''): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{f}' {o}/>"
def c(x,y,R,f,o=''): return f"<circle cx='{x}' cy='{y}' r='{R}' fill='{f}' {o}/>"
def e(x,y,a,b,f,o=''): return f"<ellipse cx='{x}' cy='{y}' rx='{a}' ry='{b}' fill='{f}' {o}/>"
def p(d,f='none',s='none',w=0,o=''): return f"<path d='{d}' fill='{f}' stroke='{s}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' {o}/>"
def t(x,y,s,z=40,f=N,a='middle',o=''): return ''.join(f"<text x='{x}' y='{y+i*z*1.25}' font-size='{z}' fill='{f}' text-anchor='{a}' {F} {o}>{l}</text>" for i,l in enumerate(s.split('|')))
def g(s,x=0,y=0,k=1,q=0): return f"<g transform='translate({x} {y}) rotate({q}) scale({k})'>{s}</g>"
def tay(d,ao,x,y,w=40): return p(d,s=ao,w=w)+c(x,y,w*.56,DA)
def bong(x,y,w,h,s,duoi,z=40,nen='#fff',mau=N):  # bong bóng lời thoại, duoi = (x gốc, x mũi, y mũi)
    a,b,q=duoi; by=y+h if q>y else y
    n=len(s.split('|')); 
    return p(f'M{a-24} {by-6} L{b} {q} L{a+24} {by-6}Z',nen,N,6)+r(x,y,w,h,nen,38,f"stroke='{N}' stroke-width='6'")+p(f'M{a-21} {by-5} L{b} {q-9} L{a+21} {by-5}Z',nen)+t(x+w/2,y+h/2-(n-1)*z*.625+z*.35,s,z,mau)
def dau(kind,mieng='cuoi',mat='mo',nhin=0):
    s=''
    if kind=='me': s+=p('M-98 10 C-112 -112 112 -112 98 10 C104 80 116 150 70 150 L-70 150 C-116 150 -104 80 -98 10Z',TOC)
    if kind=='gai': s+=c(-104,-14,34,TOC)+c(104,-14,34,TOC)+c(-82,-30,11,C)+c(82,-30,11,C)
    s+=r(-22,60,44,50,'#EDB88F')+c(-84,12,16,DA)+c(84,12,16,DA)+e(0,6,84,86,DA)
    if kind=='me': s+=p('M-88 6 C-100 -124 100 -124 88 6 C70 -30 40 -46 6 -52 C-20 -34 -60 -20 -88 6Z',TOC)
    if kind=='gai': s+=p('M-90 2 C-100 -124 100 -124 90 2 C74 -26 40 -34 0 -34 C-40 -34 -74 -26 -90 2Z',TOC)
    if kind=='be': s+=p('M-90 0 C-100 -112 100 -112 90 0 C80 -22 66 -36 50 -40 L30 -24 L8 -44 L-16 -24 L-44 -42 C-66 -34 -80 -20 -90 0Z',TOC)
    if kind=='ba': s+=p('M-90 4 C-104 -100 -40 -118 10 -104 C70 -112 104 -70 90 4 C84 -20 78 -32 66 -42 C20 -30 -30 -34 -64 -46 C-78 -30 -84 -16 -90 4Z',TOC)
    if mat=='mo': s+=c(-32+nhin,10,9,TOC)+c(32+nhin,10,9,TOC)
    if mat=='cuoi': s+=p('M-46 12 Q-32 -4 -18 12 M18 12 Q32 -4 46 12',s=TOC,w=7)
    if mat=='xuong': s+=p('M-46 10 Q-32 24 -18 10 M18 10 Q32 24 46 10',s=TOC,w=7)
    if mat=='lo': s+=c(-32+nhin,12,9,TOC)+c(32+nhin,12,9,TOC)+p('M-50 -8 L-20 -18 M20 -18 L50 -8',s=TOC,w=7)
    s+=e(-52,38,15,10,'#F19A7E',"opacity='.55'")+e(52,38,15,10,'#F19A7E',"opacity='.55'")
    s+={'cuoi':p('M-22 42 Q0 66 22 42',s='#B4502F',w=7),'ha':p('M-24 40 Q0 44 24 40 Q18 72 0 72 Q-18 72 -24 40Z','#B4502F'),'buon':p('M-20 56 Q0 40 20 56',s='#B4502F',w=7),'ngang':p('M-16 50 L16 50',s='#B4502F',w=7)}[mieng]
    return s
def than(ao,w=150,h=260): return p(f'M{-w/2} {h} L{-w/2} 60 Q{-w/2} 0 {-w/2+60} 0 L{w/2-60} 0 Q{w/2} 0 {w/2} 60 L{w/2} {h}Z',ao)+p('M-26 0 Q0 26 26 0Z',DA)
def nguoi(x,y,k,kind,ao,w=170,h=300,**o): return g(g(than(ao,w,h),0,98)+dau(kind,**o),x,y,k)
def nen(a,b,y): return r(0,0,928,904,a)+r(0,y,928,904-y,b)
def luu(ten,s): open(os.path.join(RA,ten+'.svg'),'w').write(f"<svg xmlns='http://www.w3.org/2000/svg' width='928' height='904' viewBox='0 0 928 904'>{s}</svg>")
def cay(x,y,k=1): return g(r(-46,0,92,76,C,12)+r(-56,-10,112,26,'#D9731F',8)+p('M0 -8 C0 -60 -4 -90 0 -120',s=X,w=10)+p('M0 -60 C-60 -60 -70 -100 -74 -118 C-30 -122 -4 -100 0 -60Z',X)+p('M0 -90 C50 -90 66 -130 68 -150 C26 -150 2 -130 0 -90Z','#7FB08A'),x,y,k)
def dt(x,y,k=1,q=0): return g(r(-48,-80,96,160,N,16)+r(-38,-62,76,120,'#BFE3F2',6)+p('M-14 -26 L24 -2 L-14 22Z',C),x,y,k,q)

# Bài 5: con ôm điện thoại xin chơi, mẹ đứng lo
s=nen('#FCE3C1','#F3CE9F',690)+r(60,250,190,200,'#BFE3F2',18,f"stroke='#fff' stroke-width='14'")+p('M155 250 V450 M60 350 H250',s='#fff',w=10)
s+=r(60,560,480,170,'#7FA7B8',50)+r(30,660,540,150,'#6A94A6',46)+r(70,800,40,50,TOC,8)+r(490,800,40,50,TOC,8)
s+=p('M250 830 L240 904 M350 830 L360 904',s=N,w=70)+r(194,800,212,60,N,26)+nguoi(300,490,1.12,'be',C,w=190,h=190,mieng='ha')+tay('M212 660 Q190 740 262 748',C,266,748,44)+tay('M388 660 Q412 740 338 748',C,336,748,44)+dt(300,730,.92)
s+=nguoi(735,390,1.18,'me',N,w=190,h=420,mieng='buon',mat='lo',nhin=-6)+tay('M640 560 Q560 640 640 690',N,650,690,46)+tay('M832 560 Q900 470 846 436',N,838,430,46)
s+=bong(40,44,470,150,'Mẹ ơi, cho con|chơi xíu nha!',(300,300,268),44)
s+=c(724,254,10,'#fff')+c(700,222,16,'#fff')+r(580,40,310,150,'#fff',70)+t(735,104,'Biết làm sao|cho phải đây?',36,'#B4502F')
luu('vgh-choi-game-xiu-nha',s)

# Bài 7: vỏ quýt mới bóc và vỏ quýt một tiếng sau
def quyt(x,y,k,a,b,kho):
    la=''
    for q in (0,72,144,216,288):
        la+=f"<g transform='rotate({q})'>"+(p('M-34 -20 C-64 -90 -40 -150 0 -172 C40 -150 64 -90 34 -20Z',a)+p('M-20 -30 C-40 -86 -26 -128 0 -146 C26 -128 40 -86 20 -30Z',b) if not kho else p('M-40 -6 C-62 -56 -34 -84 -44 -112 C-20 -140 14 -110 34 -128 C36 -90 58 -56 40 -6Z',a,'#7A4517',5)+p('M-6 -34 C-16 -60 10 -76 -4 -104 M10 -40 C16 -60 4 -70 12 -92',s='#7A4517',w=5))+'</g>'
    if kho: la+=c(0,0,34,a)+p('M-14 -8 L14 10 M12 -12 L-10 14',s='#7A4517',w=5)
    return g(la,x,y,k)
s=nen('#FCE3C1','#C98F56',560)+r(0,560,928,16,'#B47A43')
s+=r(612,60,250,180,'#fff',20)+r(630,78,214,70,'#DDEBF0',10)+p('M650 176 q14 24 0 48 M700 176 q14 24 0 48 M750 176 q14 24 0 48 M800 176 q14 24 0 48',s='#7FB8CE',w=9)+t(330,130,'Ngồi máy lạnh',48,N)+t(330,190,'cả ngày…',48,N)
s+=e(240,650,196,44,'#A8703C',"opacity='.5'")+e(690,668,160,36,'#A8703C',"opacity='.5'")
s+=quyt(240,500,1.02,C,'#FFE3B8',0)+c(240,500,74,C)+p('M240 430 V570 M178 466 Q240 500 302 466 M178 534 Q240 500 302 534',s='#FFC27D',w=6)
s+=quyt(690,540,1.05,'#B9732F','#C98F56',1)
s+=p('M430 520 H510 M486 494 L514 520 L486 546',s=N,w=14)
s+=r(82,760,316,84,'#fff',42)+t(240,817,'Mới bóc',44,N)+r(518,760,344,84,N,42)+t(690,817,'1 tiếng sau',44,'#fff')
luu('viba-trai-quyt',s)

# Bài 9: đón con, mẹ chỉ hỏi điểm
s=nen('#CFE8F0','#BFD9A8',690)+r(500,250,400,440,'#FBE7CC')+p('M470 260 L700 130 L930 260Z',C)+r(640,520,120,170,TOC,10)+t(700,226,'TRƯỜNG',34,'#fff')
for x in (540,790): s+=r(x,320,80,90,'#fff',8)+r(x+8,328,64,74,'#8FC3D6',6)
s+=nguoi(270,370,1.22,'me',N,w=190,h=440,mieng='ngang')+tay('M186 560 Q140 680 190 760',N,190,764,46)+tay('M362 560 Q440 640 486 700',N,492,704,46)
s+=nguoi(640,560,1.0,'be','#fff',w=160,h=250,mieng='buon',mat='xuong')+r(548,670,34,140,C,14)+r(698,670,34,140,C,14)+tay('M570 690 Q530 710 500 710','#fff',496,706,40)+tay('M712 700 Q740 770 716 810','#fff',716,812,40)
s+=bong(40,40,440,150,'Hôm nay con|được mấy điểm?',(270,270,232),43)
s+=c(728,440,10,'#fff')+c(752,412,15,'#fff')+r(690,300,200,100,'#fff',50)+t(790,362,'. . .',54,'#B4502F')
luu('vgh-hoi-con-cau-khac',s)

# Bài 12: tay cứ đưa lên sờ mụn
s=nen('#FCE3C1','#C98F56',760)
s+=g(than(N,330,420),440,560)+g(dau('me',mieng='ngang',mat='mo',nhin=14),440,390,2.35)
s+=c(560,470,24,'#E8604C')+c(553,462,8,'#F9A596')+p('M604 420 L636 402 M612 470 L652 470 M600 516 L630 538',s='#E8604C',w=10)
s+=p('M800 904 C840 760 800 680 740 620',s=N,w=96)+g(p('M-10 0 C-60 -10 -120 -40 -146 -66',s=DA,w=36)+c(20,20,62,DA)+p('M10 50 C-30 50 -56 36 -66 24',s='#EDB88F',w=32)+p('M22 74 C-14 82 -40 74 -50 62',s='#EDB88F',w=30),730,570)
s+=bong(36,40,390,140,'Sờ có một chút|thôi mà…',(300,330,232),41)
s+=r(56,650,250,170,'#33586B',14)+r(70,664,222,140,'#BFE3F2',8)+p('M92 700 H230 M92 732 H260 M92 764 H200',s='#fff',w=11)+r(26,820,310,24,'#24404F',12)
luu('viba-ngon-tay-vi-dieu',s)

# Bài 13: ngồi cạnh con, học cây lớn lên qua game
s=nen('#E3F0DE','#C98F56',650)+cay(100,560,1.0)
s+=nguoi(270,330,1.16,'me',N,w=190,h=300,mieng='cuoi',mat='cuoi')+nguoi(640,380,1.12,'gai',C,w=180,h=260,mieng='ha')
s+=r(0,650,928,254,'#C98F56')+r(0,650,928,16,'#B47A43')
s+=g(r(-210,-130,420,260,N,26)+r(-190,-110,380,220,'#EAF6E4',12)+e(-120,62,34,14,'#A8703C')+c(-120,40,12,'#7A4517')+e(0,62,34,14,'#A8703C')+p('M0 56 V10 M0 26 C-22 24 -28 8 -30 0 C-10 -2 0 8 0 26 M0 16 C20 14 26 0 28 -8 C10 -10 0 0 0 16',X,X,6)+e(120,62,34,14,'#A8703C')+r(112,0,16,60,'#7A4517')+c(120,-10,38,X)+c(106,-18,8,C)+c(134,-2,8,C)+p('M-78 30 H-46 M-56 20 L-44 30 L-56 40 M44 30 H70 M60 20 L72 30 L60 40',s=C,w=7)+t(0,-74,'Hạt lớn thành cây',30,N),464,730)
s+=tay('M360 520 Q400 570 330 600',N,322,602,44)+tay('M736 560 Q770 650 690 690',C,676,694,44)
s+=bong(520,40,370,140,'Mẹ ơi, hạt|nảy mầm rồi!',(650,650,262),42)
luu('vgh-khong-phai-doi-game',s)

# Bài 18: bữa cơm cuối năm, nói lời cảm ơn
s=nen('#0E5378','#0B4666',640)+c(464,-40,190,V,"opacity='.28'")+p('M464 0 V70',s=K,w=8)+p('M384 130 Q464 20 544 130Z',C)+e(464,130,80,14,V)
s+=nguoi(170,410,1.1,'ba',X,w=180,h=210,mieng='cuoi',mat='cuoi')+nguoi(760,410,1.1,'me',C,w=180,h=210,mieng='cuoi',mat='cuoi')+nguoi(464,480,1.0,'gai',V,w=160,h=240,mieng='ha')
s+=e(464,770,440,130,'#A8703C')+e(464,752,440,130,'#C98F56')
s+=e(464,740,96,36,'#fff')+e(464,732,74,24,'#E98B5A')+p('M420 732 q20 -14 40 0 t40 0',s=X,w=9)
for x,y in((250,760),(680,760)): s+=e(x,y+8,70,26,'#fff')+e(x,y,54,17,X if x<400 else V)
for x,y in((180,820),(464,836),(750,820)): s+=p(f'M{x-42} {y-20} H{x+42} Q{x+36} {y+24} {x} {y+24} Q{x-36} {y+24} {x-42} {y-20}Z','#fff')+e(x,y-20,42,13,K)
for x,y in((388,694),(540,694)): s+=p(f'M{x+8} {y-60} q-14 -16 0 -32 t0 -32',s='#fff',w=0)
s+=bong(24,150,330,126,'Ba cảm ơn|con gái ba',(170,170,308),37)+bong(588,150,320,126,'Con cảm ơn|mẹ!',(640,560,430),37)
luu('vgh-cau-biet-on-cuoi-nam',s)

# Bài 19: danh sách dài bỏ quên và một chậu mầm nhỏ
s=nen('#FCE3C1','#C98F56',700)+r(0,700,928,16,'#B47A43')
giay=r(-170,-270,340,560,'#fff',10,"stroke='#E3D2B8' stroke-width='5'")+t(0,-200,'Mục tiêu 2026',38,N)
for i,l in enumerate(['Dậy 5 giờ','Đọc 50 cuốn sách','Chạy bộ mỗi ngày','Học tiếng Anh','Uống đủ nước']):
    y=-130+i*78; giay+=r(-140,y-24,32,32,'none',6,f"stroke='{C}' stroke-width='6'")+t(-92,y+4,l,27,'#7C8B93','start')
s+=e(270,712,190,26,'#A8703C',"opacity='.5'")+g(giay,264,420,1,-6)
s+=e(690,840,130,22,'#A8703C',"opacity='.5'")+cay(690,700,1.75)
s+=bong(500,170,390,150,'Mỗi ngày chỉ|5 phút thôi',(690,690,398),45)
luu('nam-moi-nho-xiu',s)

# Bài 20: hồi nhỏ ăn xoài cả vỏ
def xoai(x,y,k=1,q=0,can=0): 
    a=p('M-60 10 C-70 -50 -10 -84 40 -62 C86 -40 76 40 20 62 C-20 76 -54 56 -60 10Z','#F4B63C')+p('M-20 -66 C10 -84 60 -70 66 -20 C50 -46 20 -56 -20 -66Z','#7FB08A')
    if can: a+=c(-56,-6,22,'#FFE08A')+c(-46,26,20,'#FFE08A')
    return g(a,x,y,k,q)
s=nen('#CFE8F0','#BFD9A8',740)+r(640,240,110,600,'#8A5A34',30)+p('M690 460 C560 420 420 420 300 440',s='#8A5A34',w=54)
for x,y,R in((660,120,170),(820,200,150),(500,130,130),(880,60,130),(360,60,110)): s+=c(x,y,R,X)
for x,y,R in((620,90,80),(800,140,70),(470,110,60)): s+=c(x,y,R,'#7FB08A',"opacity='.6'")
for x,y in((520,270),(780,350),(640,250),(410,170)): s+=p(f'M{x} {y-90} V{y-40}',s='#4C7657',w=7)+xoai(x,y,.72,20)
s+=p('M330 716 L320 830 M420 716 L440 830',s='#33586B',w=58)+e(306,846,46,20,TOC)+e(456,846,46,20,TOC)
s+=nguoi(375,470,1.05,'be',C,w=180,h=160,mieng='ha',mat='cuoi')+tay('M456 640 Q560 660 500 560',C,494,556,44)+xoai(462,528,.9,0,1)+tay('M296 640 Q210 700 250 760',C,252,762,44)
s+=bong(40,250,300,120,'Ngon quá!',(230,300,372),46)
luu('umikai-trai-cay-ca-vo',s)
