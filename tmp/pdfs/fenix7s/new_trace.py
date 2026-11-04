from PIL import Image,ImageDraw
import numpy as np,json
from pathlib import Path
p=Path('tmp/pdfs/fenix7s')
im=Image.open(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-733edc3e-8f0d-4444-9841-058ec2614989.jpg').convert('RGB')
f=im.width/1368
# Manually inspected envelope in the 1368-wide preview; extraction uses full-resolution pixels.
anchors=[(704,553),(767,554),(768,578),(779,587),(816,597),(840,599),(857,604),(876,613),(907,620),(940,633),(942,648),(960,663),(980,676),(1002,686),(1010,706),(1016,730),(1019,747),(1030,763),(1043,783),(1056,807),(1061,824),(1071,836),(1099,841),(1102,851),(1111,858),(1107,870),(1116,881),(1111,894),(1121,909),(1106,920),(1100,933),(1097,960),(1099,1002),(1098,1028),(1101,1045),(1118,1063),(1114,1080),(1114,1094),(1108,1113),(1102,1124),(1099,1136),(1083,1138),(1073,1146),(1061,1171),(1047,1190),(1033,1210),(1022,1235),(1016,1252),(1019,1275),(1009,1292),(995,1300),(980,1315),(959,1334),(939,1348),(915,1361),(888,1375),(861,1386),(834,1396),(803,1408),(781,1412),(760,1410),(735,1409),(716,1402),(692,1399),(674,1403),(652,1399),(630,1400),(613,1405),(591,1404),(567,1403),(542,1402),(517,1397),(494,1389),(471,1381),(457,1370),(450,1357),(444,1340),(432,1325),(416,1326),(402,1317),(396,1300),(383,1286),(378,1266),(371,1249),(370,1230),(363,1211),(353,1200),(341,1180),(330,1167),(319,1145),(312,1133),(292,1128),(283,1095),(306,1089),(311,1079),(311,1036),(310,996),(312,950),(312,906),(311,879),(293,867),(287,868),(294,836),(317,832),(333,814),(343,795),(356,777),(365,761),(385,744),(413,709),(438,677),(465,640),(489,608),(512,593),(529,590),(542,595),(554,591),(562,587),(571,591),(580,587),(590,590),(600,586),(610,586),(625,575),(661,575),(685,576),(697,571)]
coarse=Image.new('L',im.size);ImageDraw.Draw(coarse).polygon([(x*f,y*f) for x,y in anchors],fill=255)
from PIL import ImageFilter
outer=np.array(coarse.filter(ImageFilter.MaxFilter(61)))>0
core=np.array(coarse.filter(ImageFilter.MinFilter(45)))>0
a=np.array(im).astype(float);r,g,b=a[:,:,0],a[:,:,1],a[:,:,2];hi=a.max(2);lo=a.min(2)
sel=(((g-r)>-12)&((g-b)>0)&(g<180))|(((hi-lo)/(hi+1)>.4)&(r>g)&(g>b)&(lo<135))
mask=(sel&outer)|core
# Fill enclosed interior; extract only the main exterior.
ys,xs=np.where(outer);x0,x1=xs.min()-2,xs.max()+3;y0,y1=ys.min()-2,ys.max()+3
from collections import deque
out=np.zeros(mask.shape,bool);q=deque([(int(x0),int(y0))]);out[y0,x0]=True
while q:
 x,y=q.popleft()
 for u,v in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
  if x0<=u<x1 and y0<=v<y1 and not mask[v,u] and not out[v,u]:out[v,u]=True;q.append((u,v))
mask[y0:y1,x0:x1]=~out[y0:y1,x0:x1]
# Save filled mask for boundary review.
Image.fromarray((mask*255).astype('uint8')).save(p/'new_mask.png')
edges={}
for y,x in zip(*np.where(mask)):
 if not mask[y-1,x]:edges[(x,y)]=(x+1,y)
 if not mask[y,x+1]:edges[(x+1,y)]=(x+1,y+1)
 if not mask[y+1,x]:edges[(x+1,y+1)]=(x,y+1)
 if not mask[y,x-1]:edges[(x,y+1)]=(x,y)
loops=[]
while edges:
 cur=next(iter(edges));path=[]
 while cur in edges:
  path.append(cur);cur=edges.pop(cur)
 loops.append(path)
pts=np.array(max(loops,key=len),float)-.5
pts=(np.roll(pts,1,axis=0)+2*pts+np.roll(pts,-1,axis=0))/4
# Store in full-resolution coordinates, with image-to-preview conversion for review.
(p/'new_points.json').write_text(json.dumps(pts.tolist()))
view=im.resize((1368,1824));d=ImageDraw.Draw(view);line=[tuple(q/f) for q in pts];d.line(line+[line[0]],fill='red',width=1)
view.crop((260,530,1145,1435)).save(p/'new_review.png')
print('vertices',len(pts))
