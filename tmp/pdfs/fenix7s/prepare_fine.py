from pathlib import Path
p=Path('tmp/pdfs/fenix7s/draw_scaled.py')
s=p.read_text(encoding='utf-8-sig')
a=s.index('pts=');b=s.index('\nholes=',a)
s=s[:a]+"import json\npts=json.loads((root/'tmp/pdfs/fenix7s/fine_points.json').read_text())"+s[b:]
s=s.replace("c.setLineWidth(.7)","c.setLineWidth(.3)")
s=s.replace('Fenix 7S 主板轮廓 · 按直尺照片重绘','Fenix 7S 主板轮廓 · 精细描线版')
s=s.replace('边缘细节已简化；照片存在透视与遮挡，尺寸暂按约 ±1 mm 理解。','沿可见边缘细描；采样步距约 0.075 mm，不代表实物尺寸精度。')
s=s.replace('孔位仅绘制 3 个明显大孔；其他小孔未确认，不作推定。','0.1 mm 约为原图 1 像素，无法据此保证 ±0.1 mm 的尺寸精度。')
s=s.replace('用于外形讨论和初步布局；机械配合与制板前需实物复核。','阴影及元件遮挡处为人工估计；机械配合与制板前需实物复核。')
s=s.replace('约 34 mm',"约 %.1f mm' % W #") if False else s
s=s.replace("'约 34 mm'","f'约 {W:.1f} mm'").replace("'约 35 mm'","f'约 {H:.1f} mm'")
s=s.replace("'外形约 34 × 35 mm'","f'外形估算 {W:.1f} × {H:.1f} mm'")
s=s.replace('这些孔径与坐标不作为钻孔或机械加工依据。','孔位沿用可辨识大孔的估算；不作为钻孔或机械加工依据。')
# Full enlarged photo with thin vector overlay.
a=s.index("c.showPage()\ntxt(42,794,'背面原图")
b=s.index("c.showPage()\ntxt(42,794,'正面参考照片'",a)
s=s[:a]+'''c.showPage()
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
'''+s[b:]
s=s.replace('c.save()\nprint', '''c.showPage()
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
print''')
Path('tmp/pdfs/fenix7s/draw_fine.py').write_text(s,encoding='utf-8')
