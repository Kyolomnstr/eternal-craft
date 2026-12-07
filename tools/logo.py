from PIL import Image, ImageDraw, ImageFilter, ImageChops
G = {
'E': ["#######","#######","##.....","######.","######.","##.....","##.....","#######","#######"],
'T': ["#######","#######","..###..","..###..","..###..","..###..","..###..","..###..","..###.."],
'R': ["######.","#######","##...##","##...##","######.","#####..","##.###.","##..###","##...##"],
'N': ["##...##","###..##","####.##","#######","##.####","##..###","##...##","##...##","##...##"],
'A': ["..###..",".#####.","###.###","##...##","##...##","#######","#######","##...##","##...##"],
'L': ["##.....","##.....","##.....","##.....","##.....","##.....","##.....","#######","#######"],
'C': [".######","#######","###....","##.....","##.....","##.....","###....","#######",".######"],
'F': ["#######","#######","##.....","##.....","######.","######.","##.....","##.....","##....."],
}
S=14; GAP=2; DEPTH=5; OUT=3
def word_mask(word):
    w=len(word)*7+(len(word)-1)*GAP
    m=Image.new('L',(w*S,9*S),0); d=ImageDraw.Draw(m); x0=0
    for ch in word:
        for y,row in enumerate(G[ch]):
            for x,c in enumerate(row):
                if c=='#': d.rectangle([(x0+x)*S,y*S,(x0+x+1)*S-1,(y+1)*S-1],fill=255)
        x0+=7+GAP
    sh=0.12
    return m.transform((m.width+int(m.height*sh),m.height),Image.AFFINE,(1,sh,-m.height*sh,0,1,0),Image.NEAREST)
def gradient(size,top,bot):
    g=Image.new('RGB',size); d=ImageDraw.Draw(g)
    for y in range(size[1]):
        t=y/max(1,size[1]-1); d.line([(0,y),(size[0],y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    return g
def render_word(word,top,bot,side,dark):
    m=word_mask(word); pad=DEPTH*3+OUT*2+8; W,H=m.width+pad*2,m.height+pad*2
    img=Image.new('RGBA',(W,H),(0,0,0,0)); full=Image.new('L',(W,H),0)
    for i in range(DEPTH*3,0,-1): full.paste(m,(pad+i,pad+i),m)
    full.paste(m,(pad,pad),m)
    img.paste((20,10,8,255),(0,0),full.filter(ImageFilter.MaxFilter(OUT*2+1)))
    ext=Image.new('L',(W,H),0)
    for i in range(DEPTH*3,0,-1): ext.paste(m,(pad+i,pad+i),m)
    img.paste(gradient((W,H),side,dark).convert('RGBA'),(0,0),ext)
    face=Image.new('L',(W,H),0); face.paste(m,(pad,pad),m)
    img.paste(gradient((W,H),top,bot).convert('RGBA'),(0,0),face)
    hl=Image.new('L',(W,H),0); hl.paste(m,(pad,pad),m); hl2=Image.new('L',(W,H),0); hl2.paste(m,(pad,pad+S//3),m)
    band=ImageChops.subtract(hl,hl2); img.paste((255,255,240,110),(0,0),band.point(lambda v:110 if v else 0))
    return img.crop(img.getbbox())
def orb(d):
    D=d*4; o=Image.new('RGBA',(D,D),(0,0,0,0)); dr=ImageDraw.Draw(o)
    blue,orange=(40,140,255),(255,140,20)
    dr.ellipse([0,0,D-1,D-1],fill=(20,10,8,255)); m=int(D*0.05)
    dr.pieslice([m,m,D-m,D-m],90,270,fill=orange); dr.pieslice([m,m,D-m,D-m],270,90,fill=blue)
    rr=(D-2*m)//4; cx=D//2
    dr.ellipse([cx-rr,m,cx+rr,m+2*rr],fill=orange); dr.ellipse([cx-rr,D-m-2*rr,cx+rr,D-m],fill=blue)
    sh=Image.new('RGBA',(D,D),(0,0,0,0)); ImageDraw.Draw(sh).ellipse([int(D*.18),int(D*.1),int(D*.55),int(D*.4)],fill=(255,255,255,70))
    o=Image.alpha_composite(o,sh.filter(ImageFilter.GaussianBlur(D*.04))).resize((d,d),Image.LANCZOS)
    g=Image.new('RGBA',(int(d*1.6),int(d*1.6)),(0,0,0,0)); gd=ImageDraw.Draw(g); c=g.width//2
    gd.pieslice([c-d*.7,c-d*.7,c+d*.7,c+d*.7],90,270,fill=(255,150,40,110)); gd.pieslice([c-d*.7,c-d*.7,c+d*.7,c+d*.7],270,90,fill=(60,150,255,110))
    g=g.filter(ImageFilter.GaussianBlur(d*.12)); g.alpha_composite(o,((g.width-d)//2,(g.height-d)//2)); return g
eternal=render_word('ETERNAL',(255,236,90),(255,120,10),(200,70,10),(110,25,5))
craft=render_word('CRAFT',(150,235,255),(30,110,255),(20,70,200),(10,25,100))
ob=orb(int(eternal.height*1.2)); H=max(eternal.height,craft.height,ob.height)
out=Image.new('RGBA',(eternal.width+craft.width+ob.width-40,H),(0,0,0,0)); x=0
out.alpha_composite(eternal,(x,(H-eternal.height)//2)); x+=eternal.width-20
out.alpha_composite(ob,(x,(H-ob.height)//2)); x+=ob.width-20
out.alpha_composite(craft,(x,(H-craft.height)//2))
out=out.crop(out.getbbox()); out.save('eternal_craft_logo.png'); print(out.size)
