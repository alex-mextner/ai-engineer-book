import re
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor as X
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import *
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.platypus.flowables import Flowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
D='/usr/share/fonts/truetype/dejavu/DejaVuSans'
for n,f in dict(R='',B='-Bold',I='-Oblique',BI='-BoldOblique',M='Mono',MB='Mono-Bold').items(): pdfmetrics.registerFont(TTFont(n,D+f+'.ttf'))
pdfmetrics.registerFontFamily('R',normal='R',bold='B',italic='I',boldItalic='BI'); pdfmetrics.registerFontFamily('M',normal='M',bold='MB',italic='M',boldItalic='MB')
W,H=16.5*cm,23.5*cm; ML=1.6*cm; CW=W-2*ML
BLUE,DARK,TEAL,OR,GR,PU,GREY,TXT=map(X,('#007ACC','#0D1117','#00897B','#E8701A','#28A745','#6F42C1','#6B7280','#212529'))
def st(n,f='R',s=10.6,c=TXT,l=None,b=0,a=6,**k): return ParagraphStyle(n,fontName=f,fontSize=s,textColor=c,leading=l or s*1.55,spaceBefore=b,spaceAfter=a,**k)
S=dict(p=st('p'),h2=st('h2','B',15,BLUE,20,14,6,keepWithNext=1),h3=st('h3','B',12,X('#424242'),16,8,4,keepWithNext=1),li=st('li',leftIndent=16,bulletIndent=4,a=3),
 code=st('c','M',7.1,X('#383A42'),10.6,0,0),th=st('th','B',8.4,X('#FFFFFF'),11.5,0,0),td=st('td','R',8.4,TXT,12,0,0),cap=st('cap','I',9,GREY,12,2,10,alignment=1),q=st('q','I',10.5,PU,16,0,0))
def fmt(t):
    t=t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    t=re.sub(r'`([^`]+)`',r'<font name="M" size="8.4" color="#A626A4">\1</font>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2" color="#007ACC"><u>\1</u></a>',t)
    if LINKS: t=re.sub(r'\b([Гг]лав[а-я]*\s)(\d+)',r'<a href="#ch\2" color="#007ACC">\1\2</a>',t)
    return t
LINKS=False
class Anchor(Flowable):
    def __init__(s,t,lvl): super().__init__(); s.t,s.lvl,s.key=t,lvl,'a%d'%id(s)
    def wrap(s,*a): return 0,0
    def draw(s):
        s.canv.bookmarkPage(s.key); m=re.match(r'(\d+)\. ',s.t) if s.lvl==1 else None
        if m: s.canv.bookmarkPage('ch'+m.group(1))
        s.canv.addOutlineEntry(s.t,s.key,s.lvl,0)
def tab(rows,w,hdr=True,bg=None):
    t=Table([[Paragraph(fmt(c),S['th'] if hdr and i==0 else S['td']) for c in r] for i,r in enumerate(rows)],colWidths=[CW*x for x in w],repeatRows=1 if hdr else 0)
    t.setStyle(TableStyle([('ROWBACKGROUNDS',(0,1 if hdr else 0),(-1,-1),[X('#F8F9FA'),X('#FFFFFF')]),('GRID',(0,0),(-1,-1),.4,X('#DEE2E6')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),6)]+([('BACKGROUND',(0,0),(-1,0),DARK)] if hdr else [])))
    return t
KIND=dict(tip=('#E8F5E9','#2E7D32','Совет'),warn=('#FFF3E0','#E65100','Осторожно'),note=('#E3F2FD','#1565C0','Коротко'),case=('#F3E5F5','#7B1FA2','Из практики'),ask=('#FFFDE7','#9A6700','Спросят на собесе'),src=('#ECEFF1','#455A64','Источники'))
def box(kind,title,paras):
    bg,bd,lab=KIND[kind]
    inner=[Paragraph(f'<font color="{bd}"><b>{lab}{'. '+fmt(title) if title else ''}</b></font>',st('bx','B',10.5,X(bd),15,0,3))]+[Paragraph(fmt(x),st('bb',s=9.8,l=15,a=3)) for x in paras]
    t=Table([[inner]],colWidths=[CW]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),X(bg)),('LINEBEFORE',(0,0),(0,-1),4,X(bd)),('LEFTPADDING',(0,0),(-1,-1),14),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return [Spacer(1,5),t,Spacer(1,9)]
def code(txt):
    ls=[]
    for l in txt.split('\n'):
        n=len(l)-len(l.lstrip()); e=l.strip().replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
        m=re.match(r'^(.*?)(#.*)$',e)
        body,com=(m.group(1),m.group(2)) if m and '&#' not in e else (e,'')
        body=re.sub(r'\b(def|return|for|in|if|else|import|from|assert|sum|not|and|or|lambda|with|as|class)\b',r'<font color="#A626A4">\1</font>',body)
        ls.append((n,body+(f'<font color="#50A14F">{com}</font>' if com else '')))
    rows=[[Paragraph(x or '&nbsp;',ParagraphStyle('ci',parent=S['code'],leftIndent=(n+4)*4.27,firstLineIndent=-4*4.27))] for n,x in ls]
    t=Table(rows,colWidths=[CW]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),X('#F5F5F0')),('LINEBEFORE',(0,0),(0,-1),3,BLUE),('LEFTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1),('TOPPADDING',(0,0),(-1,0),7),('BOTTOMPADDING',(0,-1),(-1,-1),7)]))
    return [Spacer(1,3),t,Spacer(1,8)]
class Fig(Flowable):
    """draw(c, w, h) with the origin at the bottom left."""
    def __init__(s,h,fn): super().__init__(); s.h,s.fn=h,fn
    def wrap(s,aw,ah): return CW,s.h
    def draw(s): s.fn(s.canv,CW,s.h)
def node(c,x,y,w,h,t,col,sub=None,fs=9):
    c.setFillColor(col); c.roundRect(x,y,w,h,6,0,1); c.setFillColor(X('#FFFFFF'))
    while max(pdfmetrics.stringWidth(q,'B',fs) for q in t.split('\n'))>w-6: fs-=.2
    c.setFont('B',fs)
    ls=t.split('\n'); y0=y+h/2+(len(ls)-1)*fs*.6-fs*.35+(6 if sub else 0)
    for i,l in enumerate(ls): c.drawCentredString(x+w/2,y0-i*fs*1.2,l)
    if sub:
        z=7.6
        while pdfmetrics.stringWidth(sub,'R',z)>w-5 and z>5: z-=.2
        c.setFont('R',z); c.drawCentredString(x+w/2,y+7,sub)
def arrow(c,x1,y1,x2,y2,col=GREY):
    import math
    c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(1.4); c.line(x1,y1,x2,y2); a=math.atan2(y2-y1,x2-x1); p=c.beginPath(); p.moveTo(x2,y2)
    for d in (2.6,-2.6): p.lineTo(x2+7*math.cos(a+d),y2+7*math.sin(a+d))
    p.close(); c.drawPath(p,0,1)
def bars(data,h=150,unit='%',mx=100):
    def f(c,w,hh):
        n=len(data); rh=(hh-6)/n; lw=150
        for i,(l,v,col) in enumerate(data):
            y=hh-(i+1)*rh+4; c.setFont('R',9); c.setFillColor(TXT); c.drawRightString(lw-8,y+rh/2-6,l)
            c.setFillColor(X('#EEF1F4')); c.roundRect(lw,y,w-lw-54,rh-9,3,0,1); c.setFillColor(col); c.roundRect(lw,y,max(3,(w-lw-54)*v/mx),rh-9,3,0,1)
            c.setFillColor(TXT); c.setFont('B',9.5); c.drawString(w-46,y+rh/2-7,str(v).replace('.',',')+(unit if unit=='%' else ' '+unit if unit else ''))
    return Fig(h,f)
def banner(num,title,sub,col):
    from reportlab.pdfbase.pdfmetrics import stringWidth as sw
    fs=23
    while sw(title,'B',fs)>CW-44: fs-=1
    def f(c,w,h):
        c.setFillColor(DARK); c.roundRect(0,0,w,h,8,0,1)
        c.saveState(); q=c.beginPath(); q.roundRect(0,0,w,h,8); c.clipPath(q,0,0); c.setFillColor(col); c.setFillAlpha(.22)
        for i,r in enumerate((80,54,32)): c.circle(w-52-i*36,h-34-i*20,r,0,1)
        c.restoreState(); c.setFillColor(col); c.rect(0,0,w,5,0,1); c.setFont('B',10.5); c.drawString(20,h-34,'Введение' if num=='первая' else num if isinstance(num,str) else f'Глава {num}')
        c.setFillColor(X('#FFFFFF')); c.setFont('B',fs); c.drawString(20,h-68,title); c.setFillColor(X('#B0BEC5')); c.setFont('I',10); c.drawString(20,h-92,sub)
    return Fig(118,f)
PAL=[TEAL,BLUE,PU,OR,GR,X('#C62828'),X('#F9A825'),GREY]
def flow(items,per=4):
    """Boxes joined by arrows, wrapped into rows."""
    rows=[items[i:i+per] for i in range(0,len(items),per)]; h=len(rows)*62
    def f(c,w,hh):
        k=0
        for r,row in enumerate(rows):
            g=18; bw=(w-(per-1)*g)/per if len(rows)>1 else (w-(len(row)-1)*g)/len(row); y=hh-(r+1)*62+12
            for i,it in enumerate(row):
                t,_,sub=it.partition(':'); node(c,i*(bw+g),y,bw,44,t.strip().replace('/','\n'),PAL[k%5],sub.strip() or None,8.4)
                if i<len(row)-1: arrow(c,i*(bw+g)+bw+2,y+22,(i+1)*(bw+g)-2,y+22)
                k+=1
            if r<len(rows)-1:
                x=(len(row)-1)*(bw+g)+bw/2; c.setStrokeColor(GREY); c.setLineWidth(1.4); c.line(x,y-1,x,y-9); c.line(x,y-9,bw/2,y-9); arrow(c,bw/2,y-9,bw/2,y-17)
    return Fig(h,f)
def tick(v): return f'{v:.0f}' if abs(v)>=100 else f'{v:.2g}'.replace('.',',') if abs(v)<10 else f'{v:.0f}'
def plot(series,xl='',yl='',h=165,ymin=None,ymax=None):
    """series: [(label, [(x, y)...], color)]"""
    xs=[p[0] for s_ in series for p in s_[1]]; ys=[p[1] for s_ in series for p in s_[1]]
    a,b=min(xs),max(xs); lo=min(ys) if ymin is None else ymin; hi=max(ys) if ymax is None else ymax
    def f(c,w,hh):
        x0,y0,ww,h2=44,32,w-60,hh-62; c.setFont('R',7.4)
        for i in range(5):
            y=y0+h2*i/4; c.setStrokeColor(X('#E5E7EB')); c.setLineWidth(.6); c.line(x0,y,x0+ww,y); c.setFillColor(GREY); c.drawRightString(x0-5,y-3,tick(lo+(hi-lo)*i/4))
            x=x0+ww*i/4; c.drawCentredString(x,y0-11,tick(a+(b-a)*i/4))
        for l,ps_,col in series:
            p=c.beginPath()
            for n,(x,y) in enumerate(ps_):
                X_,Y_=x0+ww*(x-a)/(b-a),y0+h2*(min(max(y,lo),hi)-lo)/(hi-lo); (p.moveTo if n==0 else p.lineTo)(X_,Y_)
            c.setStrokeColor(col); c.setLineWidth(2.2); c.drawPath(p)
        lx=x0
        for l,_,col in series:
            c.setFillColor(col); c.rect(lx,hh-14,9,9,0,1); c.setFillColor(TXT); c.setFont('R',8); c.drawString(lx+13,hh-13,l); lx+=22+pdfmetrics.stringWidth(l,'R',8)
        c.setFillColor(GREY); c.setFont('I',8); c.drawCentredString(x0+ww/2,7,xl); c.saveState(); c.translate(9,y0+h2/2); c.rotate(90); c.drawCentredString(0,0,yl); c.restoreState()
    return Fig(h,f)
def heat(m,rows,cols,h=170,fmt_='{:.2f}',col=BLUE):
    def f(c,w,hh):
        lw=80; ch=(hh-22)/len(rows); cw=(w-lw)/len(cols); mx=max(max(r) for r in m) or 1
        for j,t in enumerate(cols): c.setFillColor(TXT); c.setFont('B',8); c.drawCentredString(lw+cw*(j+.5),hh-12,t)
        for i,r in enumerate(m):
            y=hh-22-ch*(i+1); c.setFillColor(TXT); c.setFont('B',8); c.drawRightString(lw-7,y+ch/2-3,rows[i])
            for j,v in enumerate(r):
                c.saveState(); c.setFillColor(col); c.setFillAlpha(.06+.9*v/mx); c.rect(lw+cw*j+1,y+1,cw-2,ch-2,0,1); c.restoreState()
                c.setFillColor(X('#FFFFFF') if v/mx>.55 else TXT); c.setFont('R',7.6); c.drawCentredString(lw+cw*(j+.5),y+ch/2-3,fmt_.format(v).replace('.',','))
    return Fig(h,f)
NS={}
def output(txt):
    import textwrap
    txt='\n'.join(q for l in txt.rstrip().split('\n') for q in (textwrap.wrap(l,78,subsequent_indent='  ',drop_whitespace=False) if len(l)>80 else [l]))
    rows=[[Paragraph('<font color="#8B949E">вывод</font>',st('ol','I',7,GREY,9,0,0))]]+[[Paragraph((l.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace(' ','&nbsp;') or '&nbsp;'),st('o','M',7.4,X('#E6EDF3'),10.4,0,0))] for l in txt.rstrip().split('\n')]
    t=Table(rows,colWidths=[CW]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),DARK),('LEFTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1),('TOPPADDING',(0,0),(-1,0),5),('BOTTOMPADDING',(0,-1),(-1,-1),7)]))
    return t
OUT={}
def run(src):
    """Execute a listing once per build and keep what it printed."""
    if src not in OUT:
        import io,contextlib; b=io.StringIO()
        with contextlib.redirect_stdout(b): exec(compile(src,'<book>','exec'),NS)
        OUT[src]=b.getvalue()
    return OUT[src]
def parse(src,figs):
    """Tiny markup: ## h2, ### h3, - list, | table, ``` code, ::kind title ... ::, @fig name | caption"""
    out=[]; L=src.strip('\n').split('\n'); i=0; buf=[]
    def flush():
        if buf: out.append(Paragraph(fmt(' '.join(buf)),S['p'])); buf.clear()
    while i<len(L):
        l=L[i]
        if l.startswith('```'):
            flush(); j=i+1
            while not L[j].startswith('```'): j+=1
            src='\n'.join(L[i+1:j]); blk=code(src)
            if l.strip()=='```run':
                o=run(src); blk=blk[:-1]+([output(o)] if o.strip() else [])+[Spacer(1,9)]
            elif l.strip()=='```hide': run(src); blk=[]
            blk=[KeepTogether(blk)] if blk and j-i<24 else blk; out+=blk; i=j
        elif l.startswith('::') and len(l)>2:
            flush(); k,_,t=l[2:].partition(' '); j=i+1
            while L[j]!='::': j+=1
            out.append(KeepTogether(box(k,t,[x for x in L[i+1:j] if x.strip()]))); i=j
        elif l.startswith('### '): flush(); out.append(Paragraph(fmt(l[4:]),S['h3']))
        elif l.startswith('## '): flush(); out+=[Anchor(l[3:],1),Paragraph(fmt(l[3:]),S['h2'])]
        elif l.startswith('- '): flush(); out.append(Paragraph(fmt(l[2:]),S['li'],bulletText='•'))
        elif re.match(r'\d+\. ',l): flush(); n,_,t=l.partition('. '); out.append(Paragraph(fmt(t),S['li'],bulletText=n+'.'))
        elif l.startswith('|'):
            flush(); j=i; w=[float(x) for x in l.strip('|').split('|')]; j=i+1; rows=[]
            while j<len(L) and L[j].startswith('|'): rows.append([x.strip() for x in L[j][1:-1].split('|')]); j+=1
            out+=[KeepTogether([Spacer(1,3),tab(rows,w),Spacer(1,9)])] if len(rows)<=10 else [Spacer(1,3),tab(rows,w),Spacer(1,9)]; i=j-1
        elif l.startswith('@flow '):
            flush(); d,_,c=l[6:].partition(' | '); out.append(KeepTogether([Spacer(1,6),flow(d.split(';')),Paragraph(fmt(c),S['cap'])]))
        elif l.startswith('@bars '):
            flush(); d,u,c=l[6:].split(' | '); it=[x.rsplit('=',1) for x in d.split(';')]; v=[float(x[1]) for x in it]
            out.append(KeepTogether([Spacer(1,6),bars([(a.strip(),(int(q) if q==int(q) else q),PAL[k%7]) for k,((a,_),q) in enumerate(zip(it,v))],26*len(it)+8,u.strip(),100 if u.strip()=='%' else max(v)),Paragraph(fmt(c),S['cap'])]))
        elif l.startswith('@py '):
            flush(); e,_,c=l[4:].partition(' | '); out.append(KeepTogether([Spacer(1,6),eval(e,{**globals(),**NS}),Spacer(1,3),Paragraph(fmt(c),S['cap'])]))
        elif l.startswith('@fig '):
            flush(); n,_,c=l[5:].partition(' | '); hd=[out.pop()] if out and getattr(getattr(out[-1],'style',None),'name','') in ('h2','h3') else []; out.append(KeepTogether(hd+[Spacer(1,6),figs[n],Spacer(1,5),Paragraph(fmt(c),S['cap'])]))
        elif not l.strip(): flush()
        else: buf.append(l.strip())
        i+=1
    flush(); return out
