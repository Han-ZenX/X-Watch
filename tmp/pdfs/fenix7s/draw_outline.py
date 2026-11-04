from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor
from pathlib import Path
root=Path(r'G:/C++/X-Watch-master')
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
c=canvas.Canvas(str(root/'docs/Fenix7S_PCB_outline.pdf'),pagesize=A4)
c.setTitle('Fenix 7S PCB approximate outline')
def text(x,y,s,size=11):
 c.setFont('STSong-Light',size); c.setFillColor(HexColor('#172b3a')); c.drawString(x,y,s)
text(42,795,'Fenix 7S 主板外轮廓草图',22)
text(42,770,'按 Ricardo 实拍描绘 | 未校准比例 | 非生产尺寸图',11)
# Coordinates are traced from the supplied photograph, retaining its perspective.
pts=[(811,78),(832,91),(861,101),(882,96),(904,106),(922,99),(943,108),(965,91),(1046,108),(1064,83),(1146,98),(1145,134),(1207,171),(1227,184),(1277,207),(1328,233),(1351,266),(1365,291),(1384,319),(1408,336),(1425,375),(1424,409),(1434,452),(1442,494),(1458,547),(1486,558),(1483,581),(1494,598),(1486,618),(1495,640),(1488,664),(1468,669),(1456,717),(1445,771),(1434,811),(1445,841),(1435,865),(1417,891),(1402,923),(1371,927),(1339,949),(1309,980),(1278,1017),(1265,1064),(1236,1083),(1208,1101),(1194,1122),(1147,1145),(1098,1158),(1058,1170),(1014,1177),(966,1184),(930,1170),(884,1144),(829,1136),(771,1134),(710,1119),(658,1104),(615,1076),(573,1048),(563,1023),(533,985),(511,949),(490,932),(479,894),(476,856),(454,820),(444,780),(428,735),(410,722),(406,677),(444,666),(455,609),(467,549),(477,486),(486,427),(488,402),(469,388),(485,351),(503,355),(556,309),(590,269),(628,237),(672,198),(720,153),(766,105)]
holes=[(647,298,28),(1244,974,25),(938,1126,30),(655,438,10),(1345,319,10),(1389,834,10),(767,1010,9)]
def trace(x,y,w,overlay=False):
 scale=w/1120
 def xy(a,b):return x+(a-390)*scale,y+(1200-b)*scale
 c.setStrokeColor(HexColor('#eb3a24') if overlay else HexColor('#173c4b'));c.setLineWidth(1.1)
 p=c.beginPath();p.moveTo(*xy(*pts[0]))
 for q in pts[1:]:p.lineTo(*xy(*q))
 p.close();c.drawPath(p)
 for a,b,r in holes:c.circle(*xy(a,b),r*scale,stroke=1,fill=0)
trace(79,270,440)
text(42,230,'实线：照片可辨识外边缘的近似描线；圆圈：可辨识孔位。',11)
text(42,210,'局部边缘被屏蔽罩、触点或元件遮挡，已按可见边界近似连接。',11)
text(42,190,'保留原照片透视；孔径、孔距及外形尺寸均未标定。',11)
text(42,155,'来源：Ricardo，商品编号 1306975480（用户确认作为目标板参考）。',10)
c.linkURL('https://www.ricardo.ch/de/a/garmin-fenix-7s-motherboard-1306975480/',(42,150,550,170))
text(42,134,'补充资料：Garmin A04110 Internal Photos R2，5622645。',10)
text(42,117,'认证原始图尚未成功读取，本草图几何仅依据 Ricardo 照片。',10)
c.linkURL('https://fccid.io/IPH-A04110/Internal-Photos/A04110-Internal-Photos-R2-5622645',(42,129,550,148))
text(42,68,'用途：外形讨论与初步布局参考；实际制板前需实物尺寸校准。',10)
c.showPage()
text(42,795,'照片与描线对照',22)
text(42,768,'同一视角叠加，便于检查外轮廓和孔位；未作透视校正。',11)
# Match image coordinates exactly to the tracing coordinate transformation.
w=520;s=w/1793;ix=38;iy=180
c.drawImage(str(root/'tmp/pdfs/fenix7s/reference.jpg'),ix,iy,width=w,height=1350*s)
trace(ix+390*s,iy+150*s,1120*s,True)
text(42,145,'红线：近似外轮廓与孔位。细小齿口已适当简化。',11)
c.save()
print(root/'docs/Fenix7S_PCB_outline.pdf')
