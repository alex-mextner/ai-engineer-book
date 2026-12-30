"""Vector diagrams for the linguistic representations part."""
from math import hypot
from reportlab.lib.colors import HexColor as C

INK, NAVY, TEAL, AMBER, MUTED = ('#142C42', '#304A9B', '#006E61', '#A74625', '#4E647C')
ICE, MINT, CORAL, PALE = ('#E0E8FC', '#D4EFE8', '#FFE5D7', '#F3F6FB')

def panel(c,w,h):
    c.setFillColor(C(PALE))
    c.roundRect(0,0,w,h,10,stroke=0,fill=1)
    c.setLineJoin(1)
    c.setLineCap(1)

def text(c,x,y,s,col=INK,size=9,font='R'):
    c.setFillColor(C(col)); c.setFont(font,size)
    c.drawCentredString(x,y-size*.33,s)

def box(c,x,y,w,s,bg=ICE,fg=NAVY,size=9,h=22,font='B'):
    c.setFillColor(C(bg))
    c.roundRect(x-w/2,y-h/2,w,h,4,stroke=0,fill=1)
    assert c.stringWidth(s,font,size)+4<=w, (s,w)
    text(c,x,y,s,fg,size,font)

def stroke(c,x,y,u,v,col=MUTED,lw=1.2,dash=False):
    c.setStrokeColor(C(col)); c.setLineWidth(lw)
    c.setDash([3,3] if dash else [])
    c.line(x,y,u,v); c.setDash([])

def arrow(c,x,y,u,v,col=MUTED,dash=False):
    dx,dy=u-x,v-y; d=hypot(dx,dy)
    dx/=d; dy/=d
    stroke(c,x,y,u-4*dx,v-4*dy,col,1.2,dash)
    p=c.beginPath()
    p.moveTo(u,v)
    p.lineTo(u-6*dx+2.75*dy,v-6*dy-2.75*dx)
    p.lineTo(u-6*dx-2.75*dy,v-6*dy+2.75*dx)
    p.close()
    c.setFillColor(C(col)); c.drawPath(p,stroke=0,fill=1)

def draw_lingbpe(c,w,h):
    panel(c,w,h)
    box(c,183,159,124,'с + ч     × 13',NAVY,'#FFFFFF',10)
    for x,lab,next_,shade,fg in ((95,'ё + т    × 6','сч  ·  ё  ·  т',CORAL,AMBER),
                                 (269,'е + т    × 7','сч  ·  ет  ·  …',MINT,TEAL)):
        arrow(c,183,146,x,123,fg)
        box(c,x,111,125,lab,shade,fg)
        arrow(c,x,98,x,81,fg)
        box(c,x,68,147,next_,shade,fg,10)
    text(c,95,40,'Шаг 2 · не слито',MUTED,8.5)
    text(c,269,40,'Шаг 2 · слито',MUTED,8.5)
    text(c,95,20,'счёт  × 6',AMBER,9,'B')
    text(c,269,20,'счета  × 4   ·   счету  × 3',TEAL,9,'B')

def draw_lingforms(c,w,h):
    panel(c,w,h)
    text(c,65,153,'КОНТЕКСТ',MUTED,8,'B')
    text(c,183,153,'ГРАММАТИКА',MUTED,8,'B')
    text(c,309,153,'ФОРМА',MUTED,8,'B')
    for y,a,b in [(120,'нет ошибки','род. · ед.'),(78,'ошибки есть','им. · мн.'),(36,'видим ошибки','вин. · мн.')]:
        box(c,65,y,106,a,ICE,NAVY,9)
        arrow(c,121,y,137,y)
        box(c,183,y,86,b,MINT,TEAL,8.6)
        arrow(c,229,y,267,78+(y-78)*.25,TEAL)
    box(c,309,78,82,'ошибки',INK,'#FFFFFF',11,38)

def draw_lingcase(c,w,h):
    panel(c,w,h)
    for i,(lab,bg,col) in enumerate([('Письмо',ICE,NAVY),('получила',MINT,TEAL),('страховая',ICE,NAVY)]):
        box(c,62+i*121,157,104,lab,bg,col,10)
    for x,t in [(62,'средний род'),(183,'женский род'),(304,'женский род')]:
        text(c,x,132,t,MUTED,8.5)
    box(c,62,103,96,'Nom или Acc')
    box(c,183,103,96,'V · прош. вр.',MINT,TEAL)
    box(c,304,103,96,'Nom')
    arrow(c,128,101,116,101,AMBER)
    arrow(c,237,101,250,101,TEAL)
    text(c,62,76,'Nom исключён',AMBER,9,'B')
    text(c,304,76,'Nom подходит',TEAL,9,'B')
    arrow(c,62,64,62,47,TEAL)
    arrow(c,304,64,304,47,TEAL)
    box(c,62,33,108,'дополнение',MINT,TEAL)
    box(c,304,33,108,'подлежащее',MINT,TEAL)
    text(c,183,33,'кто получил?',MUTED,8.5)

def draw_linghmm(c,w,h):
    panel(c,w,h)
    text(c,183,153,'Скрытая цепочка частей речи',NAVY,9.5,'B')
    for x,u in [(34,65),(109,161),(205,257),(301,332)]:
        arrow(c,x,113,u,113,NAVY)
    for x,t in [(23,'^'),(343,'$')]:
        text(c,x,113,t,NAVY,11,'M')
    for x,state,word in [(87,'N','цена'),(183,'N','стали'),(279,'V','выросла')]:
        box(c,x,113,39,state,NAVY,'#FFFFFF',11,28)
        arrow(c,x,96,x,68,TEAL)
        box(c,x,53,82,word,MINT,TEAL,10,24)
    text(c,183,19,'Наблюдаемые слова',TEAL,9.5,'B')

def draw_lingtrees(c,w,h):
    panel(c,w,h)
    stroke(c,183,10,183,h-10,'#CBD6E6')
    for k,heading in [(0,'PP внутри группы'),(182,'PP у команды')]:
        text(c,k+92,193,heading,NAVY,9.4,'B')
        pos={'V':(33,53),'NP':(80,53),'P':(120,53),'M':(155,53),
             'PP':(137,90),'B':(108 if not k else 57,127),
             'S':(71 if not k else 97,162)}
        pairs=[('PP','P'),('PP','M'),('S','B'),('B','NP')]
        pairs += [('S','V'),('B','PP')] if not k else [('B','V'),('S','PP')]
        for a,b in pairs:
            x,y=pos[a];u,v=pos[b]
            stroke(c,x+k,y,u+k,v,AMBER if b=='PP' else MUTED,1.8 if b=='PP' else 1)
        for n,(x,y) in pos.items():
            tag=('S' if k else 'NP') if n=='B' else 'NP' if n=='M' else n
            box(c,k+x,y,27,tag,CORAL if n=='PP' else ICE,
                AMBER if n=='PP' else NAVY,8,17)
        for n,t in zip(['V','NP','P','M'],['открой','отчёт','за','май']):
            x=pos[n][0]+k
            stroke(c,x,42,x,31)
            text(c,x,20,t,INK,8,'B')

def draw_lingdep(c,w,h):
    panel(c,w,h)
    for x,label in zip([45,135,225,315],['Анна','отправила','отчёт','клиенту']):
        box(c,x,43,83,label,MINT if x==135 else ICE,
            TEAL if x==135 else NAVY,9.2,23)
    for sx,target,y,label,col in [(124,45,88,'nsubj',NAVY),(147,225,88,'obj',NAVY),(135,315,134,'iobj',AMBER)]:
        stroke(c,sx,57,sx,y,col);stroke(c,sx,y,target,y,col)
        arrow(c,target,y,target,56,col)
        text(c,(sx+target)/2,y+11,label,col,9,'B')
    for j,head in enumerate([2,0,2,2]):
        text(c,45+90*j,17,f'{j+1}  →  {head}',MUTED,9,'M')
    text(c,70,131,'Глава · 2',TEAL,9,'B')

def draw_lingrole(c,w,h):
    panel(c,w,h)
    for x,t in [(47,'ФОРМА'),(137,'ИСТОЧНИК'),(222,'ПРЕДМЕТ'),(308,'АДРЕСАТ')]:
        text(c,x,178,t,MUTED,7.9,'B')
    for y,row in [(148,['отправил','бухгалтер','счёт','клиенту']),
                  (113,['отправлен','бухгалтером','счёт','клиенту']),
                  (78,['получил','от бухгалтера','счёт','клиент'])]:
        for x,t,bg,fg in zip([47,137,222,308],row,[ICE,MINT,CORAL,ICE],[NAVY,TEAL,AMBER,NAVY]):
            box(c,x,y,83 if x!=222 else 71,t,bg,fg,8.2)
    for x,t in [(137,'acc1'),(222,'inv7'),(308,'client2')]:
        arrow(c,x,63,x,44)
        box(c,x,30,72,t,INK,'#FFFFFF',9,20,'M')
    text(c,47,30,'Объект',INK,9,'B')

def draw_lingcoref(c,w,h):
    panel(c,w,h)
    for x,wid,s in [(49,81,'счёт 41'),(136,76,'счёт 42'),(224,88,'второго'),(316,80,'адрес')]:
        box(c,x,167,wid,s)
    for x,word in [(49,'inv41'),(180,'inv42'),(316,'addr')]:
        box(c,x,95,78,word,INK,'#FFFFFF',10,24,'M')
    for x,to in [(49,49),(136,170),(224,190),(316,316)]:
        arrow(c,x,153,to,110,NAVY)
    arrow(c,276,95,222,95,TEAL)
    text(c,248,108,'часть',TEAL,8,'B')
    box(c,247,30,92,'его',CORAL,AMBER,10,25)
    arrow(c,229,45,180,81,AMBER,True)
    arrow(c,265,45,316,81,AMBER,True)
    text(c,89,34,'Отправить что?',AMBER,10,'B')

def draw_lingscope(c,w,h):
    panel(c,w,h)
    stroke(c,183,10,183,h-10,'#CBD6E6')
    for x,a,b,title,result in [(92,'NOT','ALL','Не все','Да'),(274,'ALL','NOT','Ни один','Нет')]:
        text(c,x,188,title,INK,10,'B')
        for y,token in [(154,a),(111,b)]:
            box(c,x,y,125,'NOT → [0, 0, 1]' if x==274 and y==111 else token,CORAL if token=='NOT' else ICE,
                AMBER if token=='NOT' else NAVY,9.4)
        arrow(c,x,124,x,141)
        for dx,t in [(-45,'1'),(0,'1'),(45,'0')]:
            box(c,x+dx,64,31,t,MINT if t=='1' else CORAL,
                TEAL if t=='1' else AMBER,10)
            arrow(c,x+dx,78,x+dx*.42,98)
        text(c,x,29,'Ответ · '+result,TEAL if result=='Да' else AMBER,10,'B')

FIGS={'lingbpe':(185,draw_lingbpe),'lingforms':(173,draw_lingforms),
      'lingcase':(184,draw_lingcase),'linghmm':(175,draw_linghmm),
      'lingtrees':(212,draw_lingtrees),'lingdep':(162,draw_lingdep),
      'lingrole':(196,draw_lingrole),'lingcoref':(192,draw_lingcoref),
      'lingscope':(208,draw_lingscope)}
