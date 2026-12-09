import sys, numpy as np
from PIL import Image, ImageFilter
base, ui, out, quad = sys.argv[1], sys.argv[2], sys.argv[3], eval(sys.argv[4])
box=Image.open(base).convert('RGBA'); u=Image.open(ui).convert('RGBA')
W,H=u.size; src=[(0,0),(W,0),(W,H),(0,H)]; A=[];B=[]
for (x,y),(p,q) in zip(quad,src):
    A.append([x,y,1,0,0,0,-p*x,-p*y]); B.append(p); A.append([0,0,0,x,y,1,-q*x,-q*y]); B.append(q)
c=np.linalg.solve(np.array(A,float),np.array(B,float))
w=np.array(u.transform(box.size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC).filter(ImageFilter.GaussianBlur(.5))).astype(float)
rgb=np.array(box.convert('RGB')).astype(float); a=w[...,3:4]/255*0.88
res=Image.fromarray((rgb*(1-a)+rgb*w[...,:3]/255*a).clip(0,255).astype('uint8')).convert('RGBA'); res.putalpha(box.split()[3]); res.save(out)
