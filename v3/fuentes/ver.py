import subprocess,sys,os
os.makedirs('pg',exist_ok=True)
from concurrent.futures import ThreadPoolExecutor as T
from pypdf import PdfReader,PdfWriter
from PIL import Image
f,n,k,ancho=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);sel=[int(x) for x in sys.argv[5].split(",")] if len(sys.argv)>5 else None
r=PdfReader(f);sel=sel or range(1,len(r.pages)+1);J=[]
for i in sel:
    w=PdfWriter();w.add_page(r.pages[i-1]);o=f"pg/{n}{i:02}.pdf";w.write(o);J.append(o)
with T(5) as e:list(e.map(lambda o:subprocess.run(["qlmanage","-t","-s","1500","-o","pg",o],capture_output=True),J))
im=[Image.open(o+".png").convert("RGB") for o in J];im=[i.resize((ancho,int(i.height*ancho/i.width))) for i in im]
for a in range(0,len(im),k*2):
    g=im[a:a+k*2];h=g[0].height;S=Image.new("RGB",(ancho*k,h*(-(-len(g)//k))),"gray")
    for b,x in enumerate(g):S.paste(x,((b%k)*ancho,(b//k)*h))
    S.save(f"pg/_{n}_{a//(k*2)}.png")
