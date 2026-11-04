from pathlib import Path
p=Path('tmp/pdfs/fenix7s/fine_trace.py')
s=p.read_text(encoding='utf-8-sig')
s=s.replace('# Fill internal holes by flooding outside.', '''# Fill a conservative interior so dark components cannot create false outside inlets.
import ast
old=Path('tmp/pdfs/fenix7s/draw_scaled.py').read_text(encoding='utf-8-sig')
coarse=ast.literal_eval(old.split('pts=')[1].split('\\nholes=')[0])
core=[]
for x,y in coarse:
 v=np.array([445-x,815-y],float);v=v/(np.linalg.norm(v)+1e-9)*5
 core.append((x+v[0],y+v[1]))
ci=Image.new('L',m.size);ImageDraw.Draw(ci).polygon(core,fill=255)
a |= np.array(ci)>0
# Fill internal holes by flooding outside.''')
p.write_text(s,encoding='utf-8')
