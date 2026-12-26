from PIL import Image, ImageDraw
from pathlib import Path
img=Image.new('RGBA',(256,256),(0,0,0,0));d=ImageDraw.Draw(img)
d.rounded_rectangle([2,2,253,253],radius=50,fill='#163455')
for y,col in [(165,'#5989a2'),(127,'#78c8ce'),(89,'#8df1da')]:
    d.polygon([(36,y),(125,y-45),(218,y),(125,y+46)],fill=col)
    d.line([(36,y),(125,y+46),(218,y)],fill='#163455',width=10,joint='curve')
d.polygon([(105,94),(134,80),(173,98),(145,112)],fill='#163455')
final=Path(__file__).resolve().parents[1]/'src/icon.ico'
img.save(final, sizes=[(s,s) for s in (16,24,32,48,64,96,128,256)])
