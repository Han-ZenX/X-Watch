from PIL import Image,ImageDraw
import numpy as np
from pathlib import Path
p=Path('tmp/pdfs/fenix7s');im=Image.open(p/'new_mask.png');a=np.array(im)>0;f=3072/1368
# Ambiguous shadowed left edge, manually traced from the high-resolution image.
left=[(591,521),(594,510),(600,500),(608,491),(620,481),(633,471),(647,461),(662,450),(678,438),(694,426),(711,414),(727,402),(742,389),(755,378),(763,368),(776,359),(790,350),(804,340),(815,333),(825,324),(832,315),(834,298),(845,293),(859,289),(867,289),(873,305),(879,311)]
for y in range(round(600*f),round(880*f)):
 x=int(np.interp(y/f,[v[0] for v in left],[v[1] for v in left])*f)
 a[y,int(270*f):int(540*f)]=np.arange(int(270*f),int(540*f))>=x
# Metal overhang by H2 is excluded; the underlying PCB edge is estimated.
right=[(1175,1059),(1185,1052),(1198,1043),(1210,1036),(1223,1030),(1237,1023),(1250,1018),(1263,1018)]
for y in range(round(1175*f),round(1263*f)):
 x=int(np.interp(y/f,[v[0] for v in right],[v[1] for v in right])*f)
 a[y,int(980*f):int(1140*f)]=np.arange(int(980*f),int(1140*f))<=x
Image.fromarray((a*255).astype('uint8')).save(p/'new_mask.png')
