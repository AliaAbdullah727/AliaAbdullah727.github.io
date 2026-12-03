from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import fitz
root=Path(__file__).resolve().parents[1]
src=root.parent
out=root/'assets'
def crop(name,file,box=None):
 im=Image.open(src/file).convert('RGB'); im=im.crop(box) if box else im; im.thumbnail((1500,1500)); im.save(out/(name+'.webp'),quality=92)
def phone(name,file,box):
 im=Image.open(src/file).convert('RGB').crop(box); im.thumbnail((480,800)); bg=Image.new('RGB',(1200,800),'#e4ebe5'); im.thumbnail((460,740)); x=(1200-im.width)//2;y=(800-im.height)//2; d=ImageDraw.Draw(bg);d.rounded_rectangle((x-10,y-10,x+im.width+10,y+im.height+10),radius=20,fill='#35453d');bg.paste(im,(x,y));bg.save(out/(name+'.webp'),quality=94)
phone('clinora','Screenshot_20261203_185431.jpg',(0,0,773,1536))
phone('nutrition','Screenshot_2026-12-03-18-40-00-822.jpg',(0,256,960,1455))
crop('nutrition-features','Screenshot_2026-12-03-18-40-06-687.jpg',(0,35,960,1455))
crop('healthcare','Screenshot 2026-06-16 220254.png',(6,15,1104,626))
crop('brain','Screenshot 2026-07-20 163315.png',(12,16,1046,583))
crop('malaria','Screenshot 2026-09-24 014505.png',(0,7,1485,680))
crop('bank-overview','Screenshot 2026-10-24 203803.png',(0,14,982,585))
crop('research-interpretation','Screenshot_2026-11-14-16-32-52-444.jpg')
doc=fitz.open(src/'Statistical_Analysis_Portfolio.pdf')
for page,name in [(5,'statistics-responses'),(6,'statistics'),(7,'statistics-regression')]:
 p=doc[page]; pix=p.get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(18,85,p.rect.width-18,p.rect.height*.66)); im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples); im.save(out/(name+'.webp'),quality=93)
