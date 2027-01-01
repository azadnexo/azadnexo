from PIL import Image,ImageDraw,ImageFont
import re
from urllib.request import urlopen
import json,datetime
s=urlopen("https://github.com/users/azadnexo/contributions",timeout=30).read().decode()
repos=json.load(urlopen("https://api.github.com/users/azadnexo",timeout=30))["public_repos"]
today=datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y").upper()
cells={(int(x),int(y)):int(v) for y,x,v in re.findall(r'id="contribution-day-component-(\d+)-(\d+)" data-level="(\d)"',s)}
total=sum(map(int,re.findall(r'>(\d+) contributions? on',s)))
assert len(cells)>=365 and total>=sum(bool(v) for v in cells.values())
bg='#0d1117';mint='#65f5e4';purple='#c197ff';gray='#bdc9e6'
def panel(h):
 im=Image.new('RGB',(1080,h),bg);d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,1079,h-1),18,'#11152c','#303356');return im,d
def label(x,y,t,size=22,c=gray,b=False):
 d.text((x,y),t,font=ImageFont.truetype('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf',size),fill=c,anchor='lm')
im,d=panel(350)
label(36,41,'GitHub stats',28,'white',True);label(685,42,'PUBLIC ACTIVITY   /   '+today,18,mint,True)
for i,(v,t) in enumerate([(total,'Contributions'),(sum(bool(x) for x in cells.values()),'Active days'),(repos,'Public repo' if repos==1 else 'Public repos')]):
 x=36+346*i;label(x,103,str(v),46,[mint,purple,'#85baff'][i],True);label(x+53,108,t,23,'white')
label(36,163,'Contribution snake   /   Last 12 months',19,gray)
frames=[]
path=[]
row=4
for x in range(-12,66):
 path.append((x,row))
 for y in sorted([y for (col,y),v in cells.items() if col==x and v],reverse=row>3):
  while row!=y:
   row+=1 if row<y else -1
   path.append((x,row))
for i in range(1,len(path)):
 f=im.copy();d=ImageDraw.Draw(f)
 for (x,y),v in cells.items():
  a=38+19*x;b=196+19*y
  if (x,y) in path[:i]:v=0
  d.rounded_rectangle((a,b,a+14,b+14),3,['#252d4a','#205e66','#278f92','#34cdc0',mint][v])
 for j,(x,y) in enumerate(reversed(path[max(0,i-11):i])):
  if not 0<=x<=53:continue
  a=38+19*x;b=196+19*y
  d.rounded_rectangle((a-1,b-1,a+16,b+16),5,(210-14*j,171-12*j,255-12*j))
  if not j:
   for k in [3,10]:d.rectangle((a+10,b+k,a+12,b+k+2),bg)
 frames.append(f)
frames[0].save('stats.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)

