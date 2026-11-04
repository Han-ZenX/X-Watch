from PIL import Image,ImageDraw
import numpy as np
from pathlib import Path
p=Path('tmp/pdfs/fenix7s')
im=Image.open(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-b4e8b23f-6124-462e-ad95-e09c3db33648.png').convert('RGB')
a=np.array(im).astype(float);lo=a.min(2);hi=a.max(2)
m=((hi-lo)>14)&((hi-lo)/(hi+1)>.10)&(lo<205)
m[:630]=False;m[996:]=False;m[:,:267]=False;m[:,625:]=False
# Keep the single board component, including any holes to be handled separately.
from collections import deque
q=deque([(480,800)]);seen=set(q)
while q:
 x,y=q.popleft()
 for u,v in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
  if (u,v) not in seen and 267<=u<625 and 630<=v<996 and m[v,u]:seen.add((u,v));q.append((u,v))
mask=Image.new('L',im.size);pix=mask.load()
for x,y in seen:pix[x,y]=255
mask.save(p/'mask.png')
out=im.copy();ar=np.array(out)
for x,y in seen:
 if any((x+dx,y+dy) not in seen for dx,dy in [(-1,0),(1,0),(0,-1),(0,1)]):ar[y,x]=[255,0,0]
Image.fromarray(ar).crop((260,625,630,1000)).resize((1110,1125)).save(p/'edge_review.png')
print(len(seen))


