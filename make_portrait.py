import cv2, numpy as np, base64, io, random
from PIL import Image, ImageDraw, ImageFont
random.seed(5)
im=cv2.imread('Linkedin_photo.jpeg'); h,w=im.shape[:2]
s=lambda x,y:(int(x*w/366),int(y*h/366))
m=np.full((h,w),cv2.GC_BGD,np.uint8)
def poly(p,v): cv2.fillPoly(m,[np.array([s(*q) for q in p])],v)
poly([(150,75),(190,55),(240,80),(265,200),(285,366),(70,366),(108,240),(130,150)],cv2.GC_PR_FGD)
poly([(180,90),(215,90),(215,150),(235,200),(230,366),(140,366),(140,200),(175,160)],cv2.GC_FGD)
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
mask=((m==1)|(m==3)).astype(np.uint8)*255
g=cv2.createCLAHE(2.0,(8,8)).apply(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY))
H=450;S=2
x0,y0=s(82,52); n=s(230,230)[0]; mask=mask[y0:y0+n,x0:x0+n]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[y0:y0+n,x0:x0+n]
mask=cv2.resize(mask,(H*S,H*S)); g=cv2.resize(g,(H*S,H*S),interpolation=cv2.INTER_CUBIC)
g=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),4),-0.5,0)
txt=Image.new('L',(H*S,H*S),0); d=ImageDraw.Draw(txt)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',10)
chars="O(nlogn)dp[i]++{}<>;=&&#"; k=0
for y in range(0,H*S,9):
  for x in range(0,H*S,6):
    d.text((x,y),chars[k%len(chars)],font=f,fill=255); k+=1
t=np.clip((g/255.0-.05)*1.35,0,1)[...,None]
stops=[0,.45,1]; cols=np.array([[55,30,100],[220,95,170],[255,244,238]])
rgb=np.dstack([np.interp(t[...,0],stops,cols[:,i]) for i in range(3)])
al=(mask/255.0)*(0.42+0.58*np.array(txt)/255.0)*255
out=Image.fromarray(np.dstack([rgb,al]).astype(np.uint8),'RGBA')
out.save("p.png"); buf=io.BytesIO(); out.save(buf,'WEBP',quality=80)
uri='data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode()
W,X=1200,375
o=[f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" role="img" aria-label="Tanisha Sharma: computer science student and competitive programmer">
<style>text{{font-family:ui-monospace,Consolas,Menlo,monospace;fill:#fff1f8}}
.sl{{animation:L .9s steps(10) both}}.sr{{animation:R .9s steps(10) both}}
@keyframes L{{from{{transform:translateX(-800px)}}}}@keyframes R{{from{{transform:translateX(800px)}}}}
.a{{animation:out .01s 3.6s both}}@keyframes out{{to{{visibility:hidden}}}}
.g{{animation:g .8s steps(1) 2.8s both}}@keyframes g{{0%{{transform:none}}20%{{transform:translateX(30px)}}40%{{transform:translateX(-55px)}}60%{{transform:translateX(90px)}}80%{{transform:translateX(-160px)}}100%{{transform:translateX(0)}}}}
.on{{animation:on .5s both}}@keyframes on{{from{{opacity:0}}to{{opacity:1}}}}
.e{{stroke:#6d4a9c;stroke-width:2;fill:none}}.n{{fill:#1a0f33;stroke:#fff1f8;stroke-width:2;animation:v .4s both}}@keyframes v{{to{{fill:#ff6fb5}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.a{{display:none}}}}</style>
<rect width="1200" height="450" fill="#1a0f33"/><defs><image id="p" x="{X}" width="450" height="450" href="{uri}"/>''']
for i in range(30): o.append(f'<clipPath id="c{i}"><rect x="{X}" y="{i*15}" width="450" height="15.3"/></clipPath>')
o.append('</defs><g class="a">')
for i,t in enumerate(["O(n log n)","dp[i] = dp[i-1] + dp[i-2]","while (lo < hi)","#include <bits/stdc++.h>","def dfs(u):","gcd(a, b) = gcd(b, a % b)"]):
  x,y=[(70,90),(860,70),(120,230),(850,210),(90,370),(820,360)][i]
  o.append(f'<text class="on" style="animation-delay:{.3+i*.3}s" x="{x}" y="{y}" font-size="20" opacity=".6">{t.replace("<","&lt;").replace(">","&gt;")}</text>')
for i in range(30):
  o.append(f'<g class="{"sl" if i%2 else "sr"}" style="animation-delay:{random.random():.2f}s"><g class="g" style="animation-delay:{2.8+random.random()*.15:.2f}s"><g clip-path="url(#c{i})"><use href="#p"/></g></g></g>')
o.append('</g><g class="on" style="animation-delay:3.6s">')
def typ(t,x,y,sz,start,step,col):
  for i,ch in enumerate(t):
    if ch!=' ': o.append(f'<text class="on" style="animation-delay:{start+i*step:.2f}s;animation-duration:.05s;fill:{col}" x="{x+i*sz*.6:.1f}" y="{y}" font-size="{sz}" font-weight="700">{ch}</text>')
typ("Tanisha Sharma",60,180,66,3.8,.09,"#fff1f8")
typ("Computer Science student at IGDTUW.",62,245,25,5.1,.035,"#ffb3d7")
typ("Competitive programmer.",62,285,25,6.4,.035,"#ffb3d7")
typ("Always learning new things.",62,325,25,7.3,.035,"#ffb3d7")
N=[(930,70),(850,160),(1020,160),(800,260),(910,260),(980,260),(1090,260),(860,360),(1040,360)]
E=[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6),(4,7),(5,8)]
for a,b in E:o.append(f'<path class="e" d="M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}"/>')
for j,i in enumerate([0,1,3,4,7,2,5,8,6]):o.append(f'<circle class="n" style="animation-delay:{4.5+j*.45:.2f}s" cx="{N[i][0]}" cy="{N[i][1]}" r="17"/>')
o.append('</g></svg>')
open('images/portrait.svg','w').write(''.join(o))
