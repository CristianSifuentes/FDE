# calcula las fórmulas, las guarda como valores en caché y comprueba
import formulas,zipfile,re,shutil,json,html,openpyxl,warnings;warnings.filterwarnings("ignore")
F=__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))+"/"+"v5/Kit-FDE-v5.xlsx"
sol=formulas.ExcelModel().loads(F).finish().calculate()
val={}
for k,v in sol.items():
    m=re.match(r"'\[.*?\](.*)'!([A-Z]+\d+)$",str(k))
    if m:
        try:val[m[1].upper(),m[2]]=v.value[0,0]
        except Exception:pass
wb=openpyxl.load_workbook(F);err=[];n=0
z=zipfile.ZipFile(F);out={i.filename:z.read(i.filename) for i in z.infolist()}
for i,s in enumerate(wb):
    p=f"xl/worksheets/sheet{i+1}.xml";x=out[p].decode()
    for row in s.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith("="):
                v=val.get((s.title.upper(),c.coordinate));n+=1
                sv=str(v)
                if v is None or sv.startswith("#") or sv=="nan":err.append((s.title,c.coordinate,c.value[:60],sv));continue
                esnum=not isinstance(v,str) and not isinstance(v,bool)
                if sv=="empty":v="";esnum=False
                pat=re.compile(rf'<c r="{c.coordinate}"([^>]*)><f>(.*?)</f><v ?/?>(</v>)?</c>',re.S)
                def r(m,v=v,e=esnum):
                    a=re.sub(r' t="\w+"',"",m[1]);return f'<c r="{c.coordinate}"{a}'+("" if e else ' t="str"')+f'><f>{m[2]}</f><v>{float(v) if e else html.escape(str(v))}</v></c>'
                x,k=pat.subn(r,x)
                if k!=1:err.append((s.title,c.coordinate,"no insertado",k))
    out[p]=x.encode()
wbx=out["xl/workbook.xml"].decode();wbx=re.sub(r"<calcPr[^>]*/>",'<calcPr calcId="191029" fullCalcOnLoad="1"/>',wbx);out["xl/workbook.xml"]=wbx.encode()
with zipfile.ZipFile(F,"w",zipfile.ZIP_DEFLATED) as o:
    for k,v in out.items():o.writestr(k,v)
print(n,"fórmulas; problemas:",err)
d=openpyxl.load_workbook(F,data_only=True)
for h,cs in(("H · Calculadora","J15 J16 J22 J25 B30 B31"),("M · Medición","B6 B17 C17 C18 C19 B20 C20 C21 C22 C23 B26 C26 D26"),("P · Evaluación","H6 H19 H20"),("A · Oportunidad","B22 B23"),("N · Plan de trabajo","B13 C7"),("K · Presupuesto","C7 C13 E14"),("I · Arquitectura","B28"),("K · Riesgos","E10 F10"),("G · Auditoría","D6 C16")):
    print(h,{c:d[h][c].value for c in cs.split()})
