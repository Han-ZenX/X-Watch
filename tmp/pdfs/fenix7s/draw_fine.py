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
import json
pts=json.loads((root/'tmp/pdfs/fenix7s/fine_points.json').read_text())
holes=[(335,721,8.7,'H1'),(557,905,8.7,'H2'),(467,972,9.5,'H3')]
# Rear image rulers: roughly 101 pixels per 10 mm horizontally and 100 vertically.
sx=10.1;sy=10.0;mm=72/25.4
xmin=min(p[0] for p in pts);xmax=max(p[0] for p in pts);ymin=min(p[1] for p in pts);ymax=max(p[1] for p in pts)
W=(xmax-xmin)/sx;H=(ymax-ymin)/sy
def txt(x,y,s,size=11):
 c.setFillColor(HexColor('#203747'));c.setFont('STSong-Light',size);c.drawString(x,y,s)
def draw(x,y,k=1,labels=False):
 def xy(a,b):return x+(a-xmin)/sx*mm*k,y+(ymax-b)/sy*mm*k
 c.setStrokeColor(HexColor('#15465a'));c.setLineWidth(.3)
 p=c.beginPath();p.moveTo(*xy(*pts[0]))
 for q in pts[1:]:p.lineTo(*xy(*q))
 p.close();c.drawPath(p)
 for a,b,r,n in holes:
  xx,yy=xy(a,b);c.ellipse(xx-r/sx*mm*k,yy-r/sy*mm*k,xx+r/sx*mm*k,yy+r/sy*mm*k)
  if labels:txt(xx+8,yy+5,n,10)
 return xy

txt(42,794,'Fenix 7S 主板轮廓 · 精细描线版',20)
txt(42,768,'方向：第二张照片的背面视角；顶部为照片中的连接器一侧。',11)
x=125;y=326;k=3.5
xy=draw(x,y,k,True)
# Dimension lines, displayed values rounded to match photograph uncertainty.
c.setStrokeColor(HexColor('#6e818b'));c.setLineWidth(.5)
ww=W*mm*k;hh=H*mm*k
c.line(x,y-18,x+ww,y-18)
for xx in [x,x+ww]:c.line(xx,y-23,xx,y-8)
txt(x+ww/2-25,y-36,f'约 {W:.1f} mm',11)
c.line(x-20,y,x-20,y+hh)
for yy in [y,y+hh]:c.line(x-25,yy,x-8,yy)
c.saveState();c.translate(x-30,y+hh/2-25);c.rotate(90);txt(0,0,f'约 {H:.1f} mm',11);c.restoreState()
txt(42,254,'上图放大约 3.5 倍，便于检查形状；第 2 页为估算原尺寸。',11)
txt(42,227,'标定依据：照片直尺每 10 mm 约为横向 101、纵向 100 像素。',11)
txt(42,207,'沿可见边缘细描；采样步距约 0.075 mm，不代表实物尺寸精度。',11)
txt(42,187,'0.1 mm 约为原图 1 像素，无法据此保证 ±0.1 mm 的尺寸精度。',11)
txt(42,157,'来源：用户提供的 A04110 认证内部照片截图（正面、背面各一张）。',10)
txt(42,137,'按用户确认作为 Fenix 7S 目标板；本图未独立核验具体硬件版本。',10)
txt(42,67,'阴影及元件遮挡处为人工估计；机械配合与制板前需实物复核。',10)
c.showPage()
txt(42,794,'估算原尺寸打印图',21)
txt(42,766,'打印选择“实际大小 / 100%”，关闭“适合页面”。',12)
draw(150,530,1,True)
txt(300,583,f'外形估算 {W:.1f} × {H:.1f} mm',12)
txt(300,561,'背面视角 / 照片估算',11)
txt(42,457,'打印比例校验线：50 mm',12)
c.setStrokeColor(HexColor('#15465a'));c.setLineWidth(.3)
c.line(80,425,80+50*mm,425)
for i in range(6):
 xx=80+i*10*mm;c.line(xx,419,xx,431);txt(xx-4,403,str(i*10),10)
txt(42,357,'孔位估算（以外轮廓左下角为原点，X 向右、Y 向上；单位 mm）',11)
for i,(a,b,r,n) in enumerate(holes):
 txt(56,325-i*24,f'{n}    X ≈ {(a-xmin)/sx:.1f}    Y ≈ {(ymax-b)/sy:.1f}    孔径约 {2*r/10:.1f}',12)
txt(42,213,'打印校验只能检查纸面比例，不能消除原照片的测量误差。',11)
txt(42,190,'孔位沿用可辨识大孔的估算；不作为钻孔或机械加工依据。',11)
c.showPage()
txt(42,794,'精细描线与原图叠加',21)
txt(42,768,'红线：可见外边缘；右下阴影、字迹区域经人工修正。',11)
txt(42,748,'原图像素细节仍有限；细描并不增加原始照片的测量精度。',11)
from PIL import Image
crop=Image.open(rear).crop((260,625,630,1000))
crop.save(root/'tmp/pdfs/fenix7s/rear_crop.png')
s=1.32;ix=50;iy=155
c.drawImage(str(root/'tmp/pdfs/fenix7s/rear_crop.png'),ix,iy,width=370*s,height=375*s)
c.setStrokeColor(HexColor('#ed291d'));c.setLineWidth(.35)
p=c.beginPath();p.moveTo(ix+(pts[0][0]-260)*s,iy+(1000-pts[0][1])*s)
for a,b in pts[1:]:p.lineTo(ix+(a-260)*s,iy+(1000-b)*s)
p.close();c.drawPath(p)
for a,b,r,n in holes:c.circle(ix+(a-260)*s,iy+(1000-b)*s,r*s)
txt(42,110,'顶部细小凹口、侧边台阶和底部弧边均已细化；不再以长直线代替。',10)
c.showPage()
txt(42,794,'正面参考照片',21)
txt(42,767,'与背面视角互为翻面关系；本页保留原图，供核对边缘与孔位。',11)
c.drawImage(str(front),5,16,width=1101*.49,height=1425*.49)
c.showPage()
txt(42,794,'四区放大核对',21)
txt(42,768,'用于逐段检查描线；红线宽度仅为显示线宽。',11)
boxes=[(260,625,445,813),(445,625,630,813),(260,813,445,1000),(445,813,630,1000)]
for i,box in enumerate(boxes):
 left,top,right,bottom=box
 xx=43+(i%2)*258;yy=425-(i//2)*285;ss=1.25
 f=root/f'tmp/pdfs/fenix7s/detail_{i}.png'
 Image.open(rear).crop(box).save(f)
 c.drawImage(str(f),xx,yy,width=(right-left)*ss,height=(bottom-top)*ss)
 c.saveState();clip=c.beginPath();clip.rect(xx,yy,(right-left)*ss,(bottom-top)*ss);c.clipPath(clip,stroke=0)
 c.setStrokeColor(HexColor('#ed291d'));c.setLineWidth(.3)
 p=c.beginPath();p.moveTo(xx+(pts[0][0]-left)*ss,yy+(bottom-pts[0][1])*ss)
 for a,b in pts[1:]:p.lineTo(xx+(a-left)*ss,yy+(bottom-b)*ss)
 p.close();c.drawPath(p);c.restoreState()
 txt(xx,yy-18,['左上：斜边与顶部缺口','右上：凸台与侧边台阶','左下：侧边与底部弧边','右下：阴影区人工估计'][i],10)
txt(42,65,'需要实物 ±0.1 mm 精度时，应使用垂直标定照片或扫描，并测量孔距复核。',10)
c.save()
print('Created 4-page PDF')

