from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor
from pathlib import Path
root=Path(r'G:/C++/X-Watch-master')
front=Path(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-ecd3eabb-2347-462e-8471-4e2dd72965b6.png')
rear=Path(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-b4e8b23f-6124-462e-ad95-e09c3db33648.png')
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
c=canvas.Canvas(str(root/'docs/Fenix7S_PCB_outline.pdf'),pagesize=A4)
c.setTitle('Fenix 7S PCB outline - ruler calibrated approximation')
pts=[(456,638),(482,639),(482,649),(503,657),(519,664),(536,669),(550,678),(558,687),(568,693),(568,706),(577,718),(580,729),(588,738),(595,751),(600,761),(611,764),(612,773),(618,779),(615,786),(619,792),(612,800),(610,819),(611,844),(609,865),(603,882),(592,885),(580,903),(567,920),(551,936),(532,950),(515,962),(496,973),(480,980),(470,987),(456,985),(444,984),(434,980),(426,983),(419,980),(410,983),(402,981),(389,981),(377,980),(358,973),(343,966),(337,954),(327,944),(317,935),(310,929),(309,919),(305,911),(304,898),(298,888),(294,875),(288,869),(278,867),(275,853),(286,849),(289,830),(289,807),(289,784),(289,766),(281,759),(285,746),(293,745),(301,736),(309,719),(319,715),(333,695),(348,674),(365,652),(375,648),(387,651),(400,651),(406,647),(416,650),(422,646),(435,650),(449,649),(455,647)]
holes=[(335,721,8.7,'H1'),(557,905,8.7,'H2'),(467,972,9.5,'H3')]
# Rear image rulers: roughly 101 pixels per 10 mm horizontally and 100 vertically.
sx=10.1;sy=10.0;mm=72/25.4
xmin=min(p[0] for p in pts);xmax=max(p[0] for p in pts);ymin=min(p[1] for p in pts);ymax=max(p[1] for p in pts)
W=(xmax-xmin)/sx;H=(ymax-ymin)/sy
def txt(x,y,s,size=11):
 c.setFillColor(HexColor('#203747'));c.setFont('STSong-Light',size);c.drawString(x,y,s)
def draw(x,y,k=1,labels=False):
 def xy(a,b):return x+(a-xmin)/sx*mm*k,y+(ymax-b)/sy*mm*k
 c.setStrokeColor(HexColor('#15465a'));c.setLineWidth(.7)
 p=c.beginPath();p.moveTo(*xy(*pts[0]))
 for q in pts[1:]:p.lineTo(*xy(*q))
 p.close();c.drawPath(p)
 for a,b,r,n in holes:
  xx,yy=xy(a,b);c.ellipse(xx-r/sx*mm*k,yy-r/sy*mm*k,xx+r/sx*mm*k,yy+r/sy*mm*k)
  if labels:txt(xx+8,yy+5,n,10)
 return xy

txt(42,794,'Fenix 7S 主板轮廓 · 按直尺照片重绘',20)
txt(42,768,'方向：第二张照片的背面视角；顶部为照片中的连接器一侧。',11)
x=125;y=326;k=3.5
xy=draw(x,y,k,True)
# Dimension lines, displayed values rounded to match photograph uncertainty.
c.setStrokeColor(HexColor('#6e818b'));c.setLineWidth(.5)
ww=W*mm*k;hh=H*mm*k
c.line(x,y-18,x+ww,y-18)
for xx in [x,x+ww]:c.line(xx,y-23,xx,y-8)
txt(x+ww/2-25,y-36,'约 34 mm',11)
c.line(x-20,y,x-20,y+hh)
for yy in [y,y+hh]:c.line(x-25,yy,x-8,yy)
c.saveState();c.translate(x-30,y+hh/2-25);c.rotate(90);txt(0,0,'约 35 mm',11);c.restoreState()
txt(42,254,'上图放大约 3.5 倍，便于检查形状；第 2 页为估算原尺寸。',11)
txt(42,227,'标定依据：照片直尺每 10 mm 约为横向 101、纵向 100 像素。',11)
txt(42,207,'边缘细节已简化；照片存在透视与遮挡，尺寸暂按约 ±1 mm 理解。',11)
txt(42,187,'孔位仅绘制 3 个明显大孔；其他小孔未确认，不作推定。',11)
txt(42,157,'来源：用户提供的 A04110 认证内部照片截图（正面、背面各一张）。',10)
txt(42,137,'按用户确认作为 Fenix 7S 目标板；本图未独立核验具体硬件版本。',10)
txt(42,67,'用于外形讨论和初步布局；机械配合与制板前需实物复核。',10)
c.showPage()
txt(42,794,'估算原尺寸打印图',21)
txt(42,766,'打印选择“实际大小 / 100%”，关闭“适合页面”。',12)
draw(150,530,1,True)
txt(300,583,'外形约 34 × 35 mm',12)
txt(300,561,'背面视角 / 照片估算',11)
txt(42,457,'打印比例校验线：50 mm',12)
c.setStrokeColor(HexColor('#15465a'));c.setLineWidth(.7)
c.line(80,425,80+50*mm,425)
for i in range(6):
 xx=80+i*10*mm;c.line(xx,419,xx,431);txt(xx-4,403,str(i*10),10)
txt(42,357,'孔位估算（以外轮廓左下角为原点，X 向右、Y 向上；单位 mm）',11)
for i,(a,b,r,n) in enumerate(holes):
 txt(56,325-i*24,f'{n}    X ≈ {(a-xmin)/sx:.1f}    Y ≈ {(ymax-b)/sy:.1f}    孔径约 {2*r/10:.1f}',12)
txt(42,213,'打印校验只能检查纸面比例，不能消除原照片的测量误差。',11)
txt(42,190,'这些孔径与坐标不作为钻孔或机械加工依据。',11)
c.showPage()
txt(42,794,'背面原图与描线对照',21)
txt(42,768,'描线以本页背面照片为基准；刻度已用于估算尺寸。',11)
s=.49;ix=5;iy=16
c.drawImage(str(rear),ix,iy,width=1101*s,height=1425*s)
c.setStrokeColor(HexColor('#ef3220'));c.setLineWidth(.75)
p=c.beginPath();p.moveTo(ix+pts[0][0]*s,iy+(1425-pts[0][1])*s)
for a,b in pts[1:]:p.lineTo(ix+a*s,iy+(1425-b)*s)
p.close();c.drawPath(p)
for a,b,r,n in holes:c.circle(ix+a*s,iy+(1425-b)*s,r*s)
c.showPage()
txt(42,794,'正面参考照片',21)
txt(42,767,'与背面视角互为翻面关系；本页保留原图，供核对边缘与孔位。',11)
c.drawImage(str(front),5,16,width=1101*.49,height=1425*.49)
c.save()
print('Created 4-page PDF')

