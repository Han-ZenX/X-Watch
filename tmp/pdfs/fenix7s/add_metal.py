from PIL import Image,ImageDraw
from pathlib import Path
p=Path('tmp/pdfs/fenix7s');im=Image.open(p/'new_mask.png');d=ImageDraw.Draw(im);f=3072/1368
polys=[[(933,1179),(957,1181),(984,1178),(1008,1175),(1018,1181),(1023,1188),(1033,1193),(1042,1200),(1048,1206),(1046,1211),(1042,1219),(1032,1221),(1022,1226),(1015,1232),(1014,1241),(1007,1235),(997,1227),(961,1225),(942,1218)],[(350,1173),(342,1176),(336,1179),(334,1183),(336,1189),(340,1194),(348,1198),(356,1201),(363,1197),(367,1190),(371,1179),(368,1170),(360,1166)]]
for poly in polys:d.polygon([(x*f,y*f) for x,y in poly],fill=255)
im.save(p/'metal_mask.png')
s=(p/'new_boundary.py').read_text(encoding='utf-8-sig').replace("'new_mask.png'","'metal_mask.png'").replace("'new_points.json'","'metal_points.json'").replace("'new_review.png'","'metal_review.png'")
(p/'metal_boundary.py').write_text(s,encoding='utf-8')
