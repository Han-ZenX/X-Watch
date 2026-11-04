from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
from collections import deque,defaultdict
from pathlib import Path
p=Path('tmp/pdfs/fenix7s')
m=Image.open(p/'mask.png')
# Exclude the warm shadow at the lower right using manually inspected board-edge anchors.
clip=[(265,625),(630,625),(630,877),(608,877),(603,882),(596,882),(591,885),(586,892),(580,900),(575,907),(570,915),(568,921),(570,927),(565,933),(558,940),(551,946),(543,953),(534,959),(524,965),(515,970),(507,973),(500,976),(493,980),(485,983),(477,986),(468,988),(458,988),(449,986),(442,984),(435,982),(429,983),(423,981),(417,983),(410,981),(404,982),(397,981),(389,981),(379,980),(367,976),(356,971),(346,966),(339,959),(335,950),(327,944),(320,937),(315,932),(310,929),(308,921),(305,915),(304,906),(300,897),(296,890),(293,882),(289,875),(283,870),(277,867),(265,867)]
# Only correct the lower boundary; retain original segmented upper/left edges.
cp=Image.new('L',m.size);ImageDraw.Draw(cp).polygon(clip,fill=255)
a=np.array(m)>0;b=np.array(cp)>0
# Restrict correction to the lower-right shadow and bottom, not left boundary.
for y in range(875,996):
 for x in range(310,625):
  if not b[y,x]:a[y,x]=False
# Fill a conservative interior so dark components cannot create false outside inlets.
import ast
old=Path('tmp/pdfs/fenix7s/draw_scaled.py').read_text(encoding='utf-8-sig')
coarse=ast.literal_eval(old.split('pts=')[1].split('\nholes=')[0])
core=[]
for x,y in coarse:
 v=np.array([445-x,815-y],float);v=v/(np.linalg.norm(v)+1e-9)*5
 core.append((x+v[0],y+v[1]))
ci=Image.new('L',m.size);ImageDraw.Draw(ci).polygon(core,fill=255)
a |= np.array(ci)>0
a[882:996,450:625]=b[882:996,450:625]
# Fill internal holes by flooding outside.
out=np.zeros(a.shape,dtype=bool);q=deque([(260,620)]);out[620,260]=True
while q:
 x,y=q.popleft()
 for u,v in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
  if 260<=u<630 and 620<=v<1000 and not a[v,u] and not out[v,u]:out[v,u]=True;q.append((u,v))
a[620:1000,260:630]=~out[620:1000,260:630]
# Directed pixel-cell boundary, clockwise with image coordinates.
edges={}
for y,x in zip(*np.where(a)):
 if not a[y-1,x]:edges[(x,y)]=(x+1,y)
 if not a[y,x+1]:edges[(x+1,y)]=(x+1,y+1)
 if not a[y+1,x]:edges[(x+1,y+1)]=(x,y+1)
 if not a[y,x-1]:edges[(x,y+1)]=(x,y)
start=min(edges,key=lambda z:(z[1],z[0]));pts=[];cur=start
while cur not in pts:
 pts.append(cur);cur=edges[cur]
pts=np.array(pts,dtype=float)
# Half-pixel alignment and local averaging suppress pixel stair-steps, preserving notches.
pts-=.5
pts=(np.roll(pts,1,axis=0)+2*pts+np.roll(pts,-1,axis=0))/4
# Uniform arc-length sampling at <= 0.075 mm in the photograph calibration.
closed=np.vstack([pts,pts[0]]);d=np.linalg.norm(np.diff(closed,axis=0),axis=1);cum=np.r_[0,np.cumsum(d)]
t=np.linspace(0,cum[-1],int(np.ceil(cum[-1]/.75)),endpoint=False)
pts=np.column_stack([np.interp(t,cum,closed[:,i]) for i in range(2)])
(p/'fine_points.json').write_text(json.dumps(pts.tolist()))
im=Image.open(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-b4e8b23f-6124-462e-ad95-e09c3db33648.png').convert('RGB').crop((260,625,630,1000)).resize((1480,1500))
dr=ImageDraw.Draw(im);q=[((x-260)*4,(y-625)*4) for x,y in pts];dr.line(q+[q[0]],fill='red',width=2)
im.save(p/'fine_review.png');print('Contour points:',len(pts))

