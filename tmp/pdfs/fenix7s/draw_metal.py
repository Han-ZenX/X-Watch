from pathlib import Path
import json,numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor
root=Path(r'G:/C++/X-Watch-master');tmp=root/'tmp/pdfs/fenix7s'
src=Path(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-733edc3e-8f0d-4444-9841-058ec2614989.jpg')
f=3072/1368
pts=np.array(json.loads((tmp/'new_points.json').read_text()))/f
# Sample at 0.04 mm intervals under the provisional 34.1 mm width calibration.
xmin,ymin=pts.min(0);xmax,ymax=pts.max(0);pxmm=(xmax-xmin)/34.1
pts=np.array(json.loads((tmp/'metal_points.json').read_text()))/f
xmin,ymin=pts.min(0);xmax,ymax=pts.max(0)
cl=np.vstack([pts,pts[0]]);cum=np.r_[0,np.cumsum(np.linalg.norm(np.diff(cl,axis=0),axis=1))];t=np.arange(0,cum[-1],pxmm*.04)
pts=np.column_stack([np.interp(t,cum,cl[:,i]) for i in range(2)])
W=(xmax-xmin)/pxmm;H=(ymax-ymin)/pxmm;mm=72/25.4
holes=[(417,769,23,'H1'),(979,1196,23,'H2'),(761,1370,24,'H3')]
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
c=canvas.Canvas(str(root/'docs/Fenix7S_PCB_outline.pdf'),pagesize=(595.28,841.89));c.setTitle('Fenix 7S assembly outline including metal projections')
def txt(x,y,s,size=11):
 c.setFillColor(HexColor('#203747'));c.setFont('STSong-Light',size);c.drawString(x,y,s)
def uncertain(a,b):return False

def pathdraw(trans,overlay=False):
 c.setStrokeColor(HexColor('#eb3320') if overlay else HexColor('#15465a'));c.setLineWidth(.4)
 # Split measured visible edges from the estimated obscured arc.
 for mode in [False,True]:
  c.setDash(3,2) if mode else c.setDash()
  p=c.beginPath();active=False
  for i,a in enumerate(pts):
   b=pts[(i+1)%len(pts)]
   if uncertain(a,b)==mode:
    if not active:p.moveTo(*trans(*a))
    p.lineTo(*trans(*b));active=True
   else:active=False
  c.drawPath(p)
 c.setDash()
def outline(x,y,k,labels=True):
 def tr(a,b):return x+(a-xmin)/pxmm*mm*k,y+(ymax-b)/pxmm*mm*k
 pathdraw(tr)
 for a,b,r,n in holes:
  xx,yy=tr(a,b);c.circle(xx,yy,r/pxmm*mm*k)
  if labels:txt(xx+8,yy+7,n,10)
 return tr

txt(42,795,'Fenix 7S 主板 · 含金属凸出物外形',21)
txt(42,768,'按整块主板组件最外缘描绘，包含凸出的金属部分；背面视角。',11)
x=125;y=321;k=3.5;outline(x,y,k)
ww=W*mm*k;hh=H*mm*k
c.setStrokeColor(HexColor('#728994'));c.setLineWidth(.4)
c.line(x,y-18,x+ww,y-18)
for xx in [x,x+ww]:c.line(xx,y-23,xx,y-8)
txt(x+ww/2-39,y-36,f'估算宽 {W:.1f} mm')
c.line(x-20,y,x-20,y+hh)
for yy in [y,y+hh]:c.line(x-25,yy,x-8,yy)
c.saveState();c.translate(x-30,y+hh/2-40);c.rotate(90);txt(0,0,f'估算高 {H:.1f} mm');c.restoreState()
txt(42,246,'实线：板边与金属凸出物合并后的组件外轮廓。',11)
txt(42,223,'细描采样步距约 0.04 mm；原图轮廓经轻度平滑以抑制像素噪声。',11)
txt(42,200,'已纳入左下金属触点与右下孔旁铜箔凸出物；底部胶带处仍有歧义。',11)
txt(42,171,'沿用上一版像素 / 毫米比例；新增金属外形未重新缩放，新图无尺标。',10)
txt(42,151,'未作透视校正；宽高、孔位均为估算，不能保证实物 ±0.1 mm 精度。',10)
txt(42,74,'来源：用户上传的高分辨率主板照片；用于外形讨论和初步布局。',10)
c.showPage()
txt(42,795,'估算原尺寸打印图',21)
txt(42,767,'选择“实际大小 / 100%”打印，关闭“适合页面”。',12)
outline(150,530,1)
txt(310,582,f'约 {W:.1f} × {H:.1f} mm',12)
txt(310,559,'比例待实物尺寸校准',11)
txt(42,455,'打印校验线：50 mm',12)
c.line(80,420,80+50*mm,420)
for i in range(6):
 xx=80+i*10*mm;c.line(xx,414,xx,426);txt(xx-3,398,str(10*i),10)
txt(42,350,'孔位估算：外形包围框左下角为原点，X 向右、Y 向上（mm）。',10)
for i,(a,b,r,n) in enumerate(holes):
 txt(55,317-25*i,f'{n}    X ≈ {(a-xmin)/pxmm:.1f}    Y ≈ {(ymax-b)/pxmm:.1f}    孔径约 {2*r/pxmm:.1f}',12)
txt(42,188,'孔内有背景或金属遮挡，孔径只作示意；不可直接用于钻孔加工。',11)
txt(42,163,'尺寸显示到 0.1 mm 是数值表示，并非已达到该测量精度。',11)
c.showPage()
im=Image.open(src)
def photo(box,x,y,s,name):
 file=tmp/name;im.crop(tuple(round(v*f) for v in box)).save(file)
 l,t,r,b=box;c.drawImage(str(file),x,y,width=(r-l)*s,height=(b-t)*s)
 c.saveState();p=c.beginPath();p.rect(x,y,(r-l)*s,(b-t)*s);c.clipPath(p,stroke=0)
 pathdraw(lambda a,v:(x+(a-l)*s,y+(b-v)*s),True)
 for a,v,rad,n in holes:c.circle(x+(a-l)*s,y+(b-v)*s,rad*s)
 c.restoreState()
txt(42,795,'含金属凸出物的轮廓叠加',21)
txt(42,768,'红色细线：主板组件整体外缘，包含金属凸出物。',11)
photo((265,535,1135,1425),47,175,.57,'new_overlay.jpg')
txt(42,126,'保留顶部凹口、侧边台阶与底部起伏；金属凸出物已合并入外形。',10)
c.showPage()
txt(42,795,'局部放大核对',21)
txt(42,768,'原始高分辨率图裁切，叠加矢量描线。',11)
boxes=[(275,545,700,990),(700,545,1125,990),(275,990,700,1420),(700,990,1125,1420)]
for i,box in enumerate(boxes):
 xx=42+(i%2)*260;yy=425-(i//2)*285
 photo(box,xx,yy,.55,f'new_detail_{i}.jpg')
 txt(xx,yy-18,['左上：斜边、缺口','右上：凸台、台阶','左下：侧边、弧边','右下：含铜箔凸出物'][i],10)
txt(42,64,'需进一步校准时，应补充同平面尺寸参照或实测两孔中心距。',10)
c.save()
print('Updated 4 pages; points:',len(pts),'estimated mm:',round(W,1),round(H,1))
