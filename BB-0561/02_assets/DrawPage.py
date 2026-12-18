from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np, math,random,json
import sys
P=Path(sys.argv[1]);P.mkdir(parents=True,exist_ok=True)
random.seed(88)
w,h=1800,2400
a=Image.new('L',(w,h),232);d=ImageDraw.Draw(a)
def line(xy,c,r):d.line(xy,fill=c,width=r,joint='curve')
def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
# Moon, reflected ink washes and ridges
dot(495,868,235,182)
for k in range(21):
 x=random.randint(95,750);y=random.randint(855,1090);line((x,y,x+random.randint(80,455),y),232,random.randint(2,8))
def ridge(pts,c,amp):
 x=np.arange(w)
 y=np.interp(x,*zip(*pts))
 for interval in [145,70,32,15,8,3]:
  grid=np.arange(0,w+interval,interval)
  y+=np.interp(x,grid,[random.uniform(-1,1)*amp*(interval/70)**.6 for _ in grid])
 return [int(v) for v in y]
def pine(x,y,H,c):
 line((x,y,x,y-H),c,max(1,H//37))
 for j in range(4,29):
  t=j/30
  for s in [-1,1]:
   u=H*t**.8*random.uniform(.08,.24)*s
   yy=y-H+H*t
   d.polygon([(x,yy-H*.115),(x+u,yy+H*.02),(x+u*.4,yy),(x+u*.83,yy+H*.062),(x,yy+H*.024)],c)
for k,(pts,c,n) in enumerate([
 ([(0,920),(320,1130),(665,1030),(947,1208),(1250,1020),(1740,845),(1800,860)],190,37),
 ([(0,1120),(270,1080),(680,1360),(1050,1240),(1470,1100),(1800,970)],157,25),
 ([(0,980),(385,1260),(690,1320),(1130,1540),(1799,1390)],122,28),
 ([(0,1790),(570,1610),(1210,1370),(1650,1210),(1800,1100)],80,28),
 ([(0,1330),(390,1550),(520,1580),(980,1760),(1799,1860)],46,14)]):
 ys=ridge(pts,c,n)
 d.polygon(list(enumerate(ys))+[(w,1860),(0,1860)],c)
 for x in range(0,w,2):
  y=ys[x];end=1860
  if k>=2 and random.random()<.46:pine(x,y+10,random.randint(14,40+14*k),c)
  for j in range(y+12,end,5):
   q=((j-y)/(end-y))**1.55
   col=int(c+(222-c)*q)
   line((x,j,x+1,j+5),col,2)
for i in range(410):
 x=random.randrange(w);y=random.randint(1762,2320);u=random.randint(9,155)
 line((x,y,x+u,y),random.choice([178,193,209,224]),random.randint(1,4))
for i in range(42):
 y=1860+i*7;x=494+random.randint(-95,95);u=random.randint(30,200)
 line((x-u//2,y,x+u//2,y),random.randint(118,189),3)
# Fishing skiff
d.polygon([(824,1988),(890,2000),(1160,2000),(1218,1981),(1160,2025),(895,2025)],23)
d.pieslice((972,1950,1116,2050),180,360,26);line((997,1978,998,1999),188,6)
dot(925,1931,12,22);d.polygon([(900,1928),(925,1912),(948,1928),(909,1930)],18)
line([(928,1940),(916,1969),(913,2000)],19,15);line([(925,1950),(895,1956),(880,1941)],24,8);line((850,1900,960,2050),18,5)
for x,y,u in [(750,766,43),(845,702,36),(853,821,23),(645,649,21)]:
 line([(x-u,y-16),(x-u//3,y-10),(x,y),(x+u//3,y-15),(x+u,y-24)],37,6)
# Near shore
ys=ridge([(0,1880),(160,2100),(400,2160),(961,2450),(1350,2410),(1799,2120)],20,17)
d.polygon(list(enumerate(ys))+[(w,h),(0,h)],23)
for x in range(0,w,8):
 if x<780 or x>1440:pine(x,ys[x]+8,random.randint(42,150),25)
for x,H in [(76,545),(183,360),(308,239),(1734,403),(1640,255),(1560,176)]:pine(x,ys[x]+55,H,22)
# top reading progress and power meter
line((100,106,1698,106),163,4);line((100,106,613,106),29,7);dot(613,106,13,29)
for i in range(3):line((102+i*24,50,102+i*24,77),25,10)
d.rounded_rectangle((1610,42,1691,77),radius=6,outline=32,width=5);d.rectangle((1619,51,1671,68),32);line((1698,51,1698,68),32,6)
a.save(P/'Landscape.png')
# Original brush outlines, in page coordinates
chars={'山':[[(49,4),(53,7),(51,75)],[(11,29),(15,34),(13,81),(86,76)],[(87,25),(91,30),(87,88)]],
'月':[[(28,12),(26,60),(21,79),(8,94)],[(26,12),(79,8),(82,13),(79,91),(62,82)],[(27,36),(64,33)],[(27,59),(64,56)]],
'一':[[(7,55),(28,54),(82,48),(94,49)]],
'入':[[(29,9),(40,12),(56,50),(72,73),(95,88)],[(47,34),(35,64),(20,81),(4,91)]],
'水':[[(45,4),(52,9),(50,92),(33,81)],[(5,36),(34,32),(22,62),(2,81)],[(88,22),(58,45)],[(52,28),(68,61),(94,82)]],
'舟':[[(48,3),(37,17)],[(26,19),(23,66),(19,81),(10,94)],[(24,20),(76,16),(75,91),(60,84)],[(43,28),(55,42)],[(4,55),(94,49)],[(42,62),(55,74)]]}
polys=[]
def glyph(ch,x,y,u):
 for pts in chars[ch]:
  for i,((ax,ay),(bx,by)) in enumerate(zip(pts,pts[1:])):
   ang=math.atan2(by-ay,bx-ax);u1=math.cos(ang);v1=math.sin(ang)
   r=4.3 if u>150 else 5.25
   A=(ax-1.9*u1,ay-1.9*v1);B=(bx+1.6*u1,by+1.6*v1)
   quad=[]
   for (px,py),rr in [(A,-r*.88),(B,-r),(B,r*.87),(A,r)]:
    quad.append((x+(px-v1*rr)*u/100,y+(py+u1*rr)*u/100))
   polys.append(quad)
for i,c in enumerate('山月'):glyph(c,1345,221+328*i,293)
for j,st in enumerate(['一山入水','一月入舟']):
 for i,c in enumerate(st):glyph(c,1133-j*144,232+i*136,114)
(P/'Brush.json').write_text(json.dumps(polys))
for p in polys:d.polygon(p,16)
a.save(P/'Shanyue.png')
