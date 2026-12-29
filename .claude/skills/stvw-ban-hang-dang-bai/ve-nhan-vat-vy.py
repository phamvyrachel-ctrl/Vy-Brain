# Vẽ hình minh họa phẳng cho bài không có ảnh thật (khổ 928x904, đặt vào khung của mẫu "noi")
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


# ===== NHÂN VẬT VY (Vy dặn 29/12/2026): tóc dài xoăn nhẹ, khăn choàng xanh dương. Mọi hình vẽ dùng đúng nhân vật này. =====
KH,KD='#2E8FDB','#1F6FB2'   # khăn, nếp khăn
AOVY='#FFF8EC'
SANG='#5B443D'
def vy(x,y,k=1,ao=AOVY,w=176,h=300,be=0,mieng='cuoi',mat='mo',nhin=0,tay_sau=''):
    # tóc sau: hai bên lượn sóng nhẹ, dài quá vai
    d=215 if not be else 120
    z=1 if not be else .62
    v=lambda q:f'C{q*124} -44 {q*86} 6 {q*112} {44*z+8} C{q*144} {82*z+8} {q*92} {104*z+8} {q*122} {140*z+8} C{q*150} {172*z+8} {q*104} {190*z+8} {q*124} {d+6} C{q*120} {d+34} {q*84} {d+34} {q*56} {d+10}'
    s=''
    for q in (-1,1): s+=p(f'M{q*50} -80 {v(q)} L0 {d} L0 -80Z',TOC)
    s+=tay_sau+p(f'M{-w/2-34} {h+98} C{-w/2+4} {h*.6+98} {-w/2} 200 {-w/2} 158 Q{-w/2} 98 {-w/2+60} 98 H{w/2-60} Q{w/2} 98 {w/2} 158 C{w/2} 200 {w/2-4} {h*.6+98} {w/2+34} {h+98}Z',ao)
    # hai lọn tóc trước vai
    for q in (-1,1):
        m=lambda a:q*a
        s+=p(f'M{m(84)} -10 C{m(116)} 34 {m(82)} 62 {m(100)} 100 C{m(116)} 134 {m(80)} 150 {m(92)} {d-20} C{m(96)} {d+4} {m(76)} {d+14} {m(62)} {d+4} C{m(48)} {d-30} {m(74)} 150 {m(60)} 116 C{m(50)} 84 {m(74)} 60 {m(66)} 20Z',TOC)
        s+=p(f'M{m(88)} 40 C{m(80)} 66 {m(92)} 92 {m(84)} 124 C{m(78)} 146 {m(80)} 160 {m(78)} {d-14}',s=SANG,w=5)
    # khăn choàng xanh dương
    s+=p('M18 118 C44 150 50 190 40 236 L88 230 C92 184 78 140 56 108Z',KH)+p('M42 226 v20 M54 226 v20 M66 224 v20 M78 222 v20',s=KH,w=7)+p('M52 140 C66 170 68 196 64 216',s=KD,w=5)
    s+=p('M-74 92 C-52 70 52 70 74 92 C86 120 58 148 0 148 C-58 148 -86 120 -74 92Z',KH)+p('M-58 106 C-26 126 26 126 60 104 M-44 126 C-16 138 20 138 44 126',s=KD,w=5)
    # mặt
    s+=c(-84,12,14,DA)+c(84,12,14,DA)+e(0,6,82,84,DA)
    s+=p('M-88 22 C-104 -70 -50 -104 6 -98 C66 -104 104 -60 88 22 C84 -14 64 -46 22 -62 C-10 -34 -66 -30 -88 22Z',TOC)+p('M20 -64 C46 -56 66 -36 76 -8 M10 -66 C-16 -46 -50 -40 -70 -12',s=SANG,w=5)
    if mat=='mo': s+=c(-31+nhin,12,9,TOC)+c(31+nhin,12,9,TOC)+c(-28+nhin,9,3,'#fff')+c(34+nhin,9,3,'#fff')+p('M-46 -10 Q-32 -20 -18 -12 M18 -12 Q32 -20 46 -10',s=TOC,w=5)
    if mat=='cuoi': s+=p('M-45 14 Q-31 -2 -17 14 M17 14 Q31 -2 45 14',s=TOC,w=7)
    s+=e(-50,38,15,10,'#F19A7E',"opacity='.6'")+e(50,38,15,10,'#F19A7E',"opacity='.6'")
    s+={'cuoi':p('M-22 42 Q0 66 22 42',s='#B4502F',w=7),'ha':p('M-24 40 Q0 45 24 40 Q18 72 0 72 Q-18 72 -24 40Z','#B4502F'),'nghi':p('M-12 50 Q2 44 14 50',s='#B4502F',w=7)}[mieng]
    return g(s,x,y,k)
def tayvy(d,x,y,w=42): return p(d,s='#E9D9BE',w=w+5)+p(d,s=AOVY,w=w)+c(x,y,w*.56,DA)

# Bảng nhân vật
s=nen('#FCE3C1','#F3CE9F',760)
s+=vy(250,300,1.35,h=420,mat='cuoi',mieng='ha')+tayvy('M350 520 Q440 480 440 360',440,342,54)
s+=vy(690,450,1.1,h=420,nhin=8,mieng='cuoi')+tayvy('M600 600 Q560 690 640 700',650,700,46)+tayvy('M782 600 Q830 690 750 720',742,722,46)+g(cay(0,0,.75),696,712)
s+=bong(500,50,390,150,'Chào cả nhà,|Vy đây nè!',(680,690,330),44)
luu('nhan-vat-vy',s)

# Bài 13: Vy ngồi cạnh bé, học cây lớn lên qua game
s=nen('#E3F0DE','#C98F56',650)+cay(76,600,.9)
s+=vy(290,320,1.2,h=300,mat='cuoi')+nguoi(660,390,1.1,'gai',C,w=180,h=260,mieng='ha')
s+=r(0,650,928,254,'#C98F56')+r(0,650,928,16,'#B47A43')
s+=g(r(-210,-130,420,260,N,26)+r(-190,-110,380,220,'#EAF6E4',12)+e(-120,62,34,14,'#A8703C')+c(-120,40,12,'#7A4517')+e(0,62,34,14,'#A8703C')+p('M0 56 V10 M0 26 C-22 24 -28 8 -30 0 C-10 -2 0 8 0 26 M0 16 C20 14 26 0 28 -8 C10 -10 0 0 0 16',X,X,6)+e(120,62,34,14,'#A8703C')+r(112,0,16,60,'#7A4517')+c(120,-10,38,X)+c(106,-18,8,C)+c(134,-2,8,C)+p('M-78 30 H-46 M-56 20 L-44 30 L-56 40 M44 30 H70 M60 20 L72 30 L60 40',s=C,w=7)+t(0,-74,'Hạt lớn thành cây',30,N),490,760)
s+=tayvy('M196 560 Q150 690 288 738',292,740,46)+tay('M752 570 Q790 680 712 726',C,700,730,44)
s+=bong(520,40,380,140,'Cô Vy ơi, hạt|nảy mầm rồi!',(670,670,262),42)
luu('vgh-khong-phai-doi-game',s)

# Bài 18: Vy rủ cả nhà nói lời cảm ơn, phía sau là bàn cơm
s=nen('#0E5378','#0B4666',660)+c(640,-40,190,V,"opacity='.28'")+p('M640 0 V50',s=K,w=8)+p('M560 110 Q640 0 720 110Z',C)+e(640,110,80,14,V)
s+=nguoi(470,440,.78,'ba',X,w=180,h=210,mieng='cuoi',mat='cuoi')+nguoi(830,440,.78,'me',C,w=180,h=210,mieng='cuoi',mat='cuoi')+nguoi(650,470,.74,'gai',V,w=160,h=240,mieng='ha')
s+=e(650,690,290,92,'#A8703C')+e(650,676,290,92,'#C98F56')+e(650,664,80,28,'#fff')+e(650,658,62,18,'#E98B5A')
for x,y in((500,680),(800,680)): s+=e(x,y+6,52,19,'#fff')+e(x,y,40,12,X if x<600 else V)
for x,y in((560,730),(740,730)): s+=p(f'M{x-32} {y-15} H{x+32} Q{x+27} {y+18} {x} {y+18} Q{x-27} {y+18} {x-32} {y-15}Z','#fff')+e(x,y-15,32,10,K)
s+=bong(560,150,300,110,'Con cảm ơn mẹ!',(700,672,384),34)
s+=vy(205,470,1.3,h=420,mieng='ha',mat='cuoi')+tayvy('M310 690 Q400 740 392 640',392,622,52)
s+=bong(30,40,450,170,'Tối nay, mình nói|cảm ơn nhau nha!',(200,205,318),43)
luu('vgh-cau-biet-on-cuoi-nam',s)

# Bài 19: danh sách dài và Vy với chậu mầm nhỏ
s=nen('#FCE3C1','#C98F56',760)
giay=r(-170,-270,340,560,'#fff',10,"stroke='#E3D2B8' stroke-width='5'")+t(0,-200,'Mục tiêu 2026',38,N)
for i,l in enumerate(['Dậy 5 giờ','Đọc 50 cuốn sách','Chạy bộ mỗi ngày','Học tiếng Anh','Uống đủ nước']):
    y=-130+i*78; giay+=r(-140,y-24,32,32,'none',6,f"stroke='{C}' stroke-width='6'")+t(-92,y+4,l,27,'#7C8B93','start')
s+=g(giay,216,480,1,-6)
s+=vy(660,390,1.3,h=420,mat='cuoi')+r(0,770,928,134,'#C98F56')+r(0,770,928,16,'#B47A43')
s+=cay(664,762,1.15)+tayvy('M556 600 Q500 730 590 782',600,786,52)+tayvy('M768 600 Q828 730 736 782',728,786,52)
s+=bong(470,36,400,150,'Mỗi ngày chỉ|5 phút thôi',(660,660,246),45)
luu('nam-moi-nho-xiu',s)

# Bài 20: Vy hồi nhỏ ăn xoài cả vỏ
def xoai(x,y,k=1,q=0,can=0):
    a=p('M-60 10 C-70 -50 -10 -84 40 -62 C86 -40 76 40 20 62 C-20 76 -54 56 -60 10Z','#F4B63C')+p('M-20 -66 C10 -84 60 -70 66 -20 C50 -46 20 -56 -20 -66Z','#7FB08A')
    if can: a+=c(-56,-6,22,'#FFE08A')+c(-46,26,20,'#FFE08A')
    return g(a,x,y,k,q)
s=nen('#CFE8F0','#BFD9A8',740)+r(690,240,110,600,'#8A5A34',30)
for x,y,R in((660,120,170),(820,200,150),(500,110,120),(880,60,130)): s+=c(x,y,R,X)
for x,y,R in((620,90,80),(800,140,70),(470,90,55)): s+=c(x,y,R,'#7FB08A',"opacity='.6'")
for x,y in((560,270),(800,350),(680,260)): s+=p(f'M{x} {y-90} V{y-40}',s='#4C7657',w=7)+xoai(x,y,.72,20)
s+=p('M320 730 L312 836 M400 730 L412 836',s=DA,w=46)+e(300,850,46,20,TOC)+e(426,850,46,20,TOC)
s+=vy(360,430,1.22,h=170,be=1,mieng='ha',mat='cuoi')+tayvy('M456 620 Q590 640 548 520',544,512,46)+xoai(516,480,.95,0,1)+tayvy('M268 620 Q180 690 230 750',232,752,46)
s+=bong(40,60,350,150,'Vy hồi nhỏ|ăn vầy nè!',(300,350,304),42)
luu('umikai-trai-cay-ca-vo',s)
