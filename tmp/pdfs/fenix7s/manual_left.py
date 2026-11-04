from PIL import Image
import numpy as np
p='tmp/pdfs/fenix7s/new_mask.png';a=np.array(Image.open(p))>0;f=3072/1368
left=[(879,311),(907,312),(940,312),(970,311),(999,311),(1030,311),(1060,311),(1079,309),(1087,303),(1092,283),(1102,285),(1115,289),(1128,294),(1130,309),(1140,318),(1153,325),(1167,333),(1179,343),(1192,353),(1207,363),(1220,369)]
for y in range(round(879*f),round(1220*f)):
 x=int(np.interp(y/f,[v[0] for v in left],[v[1] for v in left])*f)
 a[y,int(270*f):int(400*f)]=np.arange(int(270*f),int(400*f))>=x
Image.fromarray((a*255).astype('uint8')).save(p)
