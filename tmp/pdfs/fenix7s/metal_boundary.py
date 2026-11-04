from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
from pathlib import Path
p=Path('tmp/pdfs/fenix7s')
im=Image.open(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-733edc3e-8f0d-4444-9841-058ec2614989.jpg').convert('RGB');f=im.width/1368
m=Image.open(p/'metal_mask.png').filter(ImageFilter.MedianFilter(5))
a=np.array(m)>0
ys,xs=np.where(a);x=int(730*f);y=np.where(a[:,x])[0][0];
while a[y,x-1]:x-=1;start=(int(x),int(y));b=(x-1,y);cur=start;pts=[]
dirs=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
for step in range(50000):
 pts.append(cur);x,y=cur
 i=dirs.index((int(b[0]-x),int(b[1]-y)))
 for j in range(1,9):
  idx=(i+j)%8;dx,dy=dirs[idx];q=(x+dx,y+dy)
  if a[q[1],q[0]]:
   prev=dirs[(idx-1)%8];b=(x+prev[0],y+prev[1]);cur=q;break
 if cur==start:break
else:raise RuntimeError('Contour did not close')
pts=np.array(pts,float)
# Gentle smoothing below the requested 0.1 mm detail scale.
pts=(np.roll(pts,2,0)+2*np.roll(pts,1,0)+3*pts+2*np.roll(pts,-1,0)+np.roll(pts,-2,0))/9
(p/'metal_points.json').write_text(json.dumps(pts.tolist()))
view=im.resize((1368,1824));d=ImageDraw.Draw(view);line=[tuple(q/f) for q in pts];d.line(line+[line[0]],fill='red',width=1)
view.crop((260,530,1145,1435)).save(p/'metal_review.png');print(len(pts))

