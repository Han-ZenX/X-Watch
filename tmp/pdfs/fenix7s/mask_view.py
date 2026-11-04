from PIL import Image
im=Image.open('tmp/pdfs/fenix7s/new_mask.png'); im.thumbnail((684,912)); im.save('tmp/pdfs/fenix7s/mask_review.png')
