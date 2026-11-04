from PIL import Image
im=Image.open(r'C:/Users/26079/AppData/Local/Temp/codex-clipboard-733edc3e-8f0d-4444-9841-058ec2614989.jpg');f=im.width/1368
for name,box in [('metal_right',(925,1150,1070,1270)),('metal_left',(315,1145,389,1225))]:
 im.crop(tuple(round(v*f) for v in box)).resize((725,600)).save('tmp/pdfs/fenix7s/'+name+'.png')
