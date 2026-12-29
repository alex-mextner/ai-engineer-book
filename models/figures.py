"""Векторные иллюстрации к главам о моделировании. Размеры в пунктах."""
from math import sqrt, hypot, exp
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase.pdfmetrics import stringWidth

FIGS = {}
INK = '#10293D'
TEAL = '#007A70'
BLUE = '#19669B'
ORANGE = '#AC4623'
SKY = '#D5EAF6'
MINT = '#D1EEE6'
PEACH = '#FCE1CE'
WHITE = '#FFFFFF'
GREY = '#516476'
HAIR = '#BACDD4'


def panel(name, height):
    def wrap(fn):
        def draw(c, w, h):
            c.saveState()
            c.scale(w/366, h/height)
            rect(c,0,0,366,height,'#F4F8FA',8)
            fn(c,366,height)
            c.restoreState()
        FIGS[name] = (height, draw)
        return draw
    return wrap


def rect(c,x,y,w,h,fill,rad=0):
    c.setFillColor(HexColor(fill) if isinstance(fill,str) else fill)
    c.roundRect(x,y,w,h,rad,stroke=0,fill=1)


def label(c,x,y,s,size=9,color=INK,font='R',align='middle'):
    s = str(s)
    c.setFont(font,size)
    c.setFillColor(HexColor(color))
    width = stringWidth(s,font,size)
    start = x if align=='left' else x-width if align=='right' else x-width/2
    assert start > -1 and start+width < 367, s
    c.drawString(start,y,s)


def line(c,x,y,r,t,color=HAIR,thick=.75,dotted=False):
    c.saveState()
    c.setLineWidth(thick)
    if dotted:
        c.setDash(2,2)
    c.setStrokeColor(HexColor(color))
    c.line(x,y,r,t)
    c.restoreState()


def dot(c,x,y,col=TEAL,r=2.5):
    c.setFillColor(HexColor(col))
    c.circle(x,y,r,stroke=0,fill=1)


def arrow(c,x,y,r,t,color=GREY):
    a,b=r-x,t-y
    d=hypot(a,b)
    u,v=a/d,b/d
    line(c,x,y,r-4*u,t-4*v,color,1)
    p=c.beginPath()
    p.moveTo(r,t)
    p.lineTo(r-6*u-2.5*v,t-6*v+2.5*u)
    p.lineTo(r-6*u+2.5*v,t-6*v-2.5*u)
    p.close()
    c.setFillColor(HexColor(color))
    c.drawPath(p,fill=1,stroke=0)


def tone(t):
    return Color(.9-.87*t,.96-.52*t,.98-.55*t)


@panel('modBase',175)
def draw_modBase(c,w,h):
    label(c,14,154,'1 000 писем',10,INK,'B','left')
    label(c,243,154,'150 со словом send',10,INK,'B','left')
    line(c,218,12,218,162)
    for y,col,k,n,t in [(107,TEAL,'Требуют действия',100,60),(59,BLUE,'Уведомления',900,90)]:
        label(c,14,y+19,k+' · '+str(n),9,INK,'B','left')
        rect(c,14,y,180,13,SKY,3)
        rect(c,14,y,180*t/n,13,col,2)
        label(c,14,y-13,f'{t} из {n} = {t/n:.0%}',8,col,'B','left')

    line(c,14,32,194,32)
    label(c,14,17,'Доля send внутри каждого класса',8,GREY,'R','left')
    rect(c,244,43,94,90,BLUE,4)
    rect(c,244,97,94,36,TEAL,4)
    label(c,291,111,'60  ·  40%',11,WHITE,'B')
    label(c,291,66,'90  ·  60%',11,WHITE,'B')
    label(c,291,26,'Состав выборки',8,GREY)
    label(c,291,14,'со словом send',8,GREY)


@panel('modSaturation',194)
def draw_modSaturation(c,w,h):
    label(c,16,173,'Вес совпадения до умножения на IDF',10,INK,'B','left')
    def x(v):return 36+v*30
    def y(v):return 44+v*49
    for v in (0,1,2.2):
        line(c,x(0),y(v),x(10),y(v),HAIR,.75,v==2.2)
        label(c,29,y(v)-3,v,8,GREY,'R','right')
    for v in range(0,11,2):
        label(c,x(v),31,v,8,GREY)
    for ratio,col,xx in ((.5,TEAL,15),(1,BLUE,129),(2,ORANGE,249)):
        def f(v):return v*2.2/(v+1.2*(.25+.75*ratio))
        for j in range(1,101):
            line(c,x((j-1)/10),y(f((j-1)/10)),x(j/10),y(f(j/10)),col,1.4)
        for i in (1,3,9):
            dot(c,x(i),y(f(i)),col,2)
        dot(c,xx,15,col,3)
        label(c,xx+8,12,'L / avg = '+str(ratio),8,col,'B','left')
    label(c,349,31,'f',8,INK,'B')


@panel('modContexts',178)
def draw_modContexts(c,w,h):
    counts=[[8,6,1,0],[7,5,0,0],[6,3,0,0],[0,0,5,9],[0,0,2,7]]
    names=['send','submit','delete','pay','refund']
    label(c,14,158,'Частоты',10,INK,'B','left')
    label(c,225,158,'Косинус с send',10,INK,'B','left')
    for j,t in enumerate(['records','form','invoice','fee']):
        label(c,71+j*39,139,t,7.5,INK,'M')
    for i,row in enumerate(counts):
        y=114-i*22
        label(c,45,y+5,names[i],8,INK,'M','right')
        for j,n in enumerate(row):
            rect(c,53+j*39,y,36,19,tone(n/9),2)
            label(c,71+j*39,y+6,n,8,WHITE if n>=6 else INK,'B')
        a=counts[0]
        norm=lambda x:sqrt(sum(t*t for t in x))
        s=sum(k*t for k,t in zip(a,row))/(norm(a)*norm(row))
        color=ORANGE if i==2 else TEAL
        rect(c,225,y+4,94,11,SKY,2)
        if s>0:rect(c,225,y+4,s*94,11,color,1)
        label(c,352,y+6,'%.3f'%s,8,color,'B','right')
    label(c,14,10,'Удалить и отправить можно одни и те же объекты.',8,ORANGE,'B','left')


@panel('modAttention',180)
def draw_modAttention(c,w,h):
    label(c,14,160,'Ключи четырёх позиций',10,INK,'B','left')
    label(c,305,160,'Выход',10,INK,'B')
    for j,word in enumerate(['Status','Paid','Paid','56.92']):
        x=78+44*j
        label(c,x,140,word,8,INK,'M')
        label(c,x,127,'K = '+['2,0','0,0','0,0','0,2'][j],7.8,GREY,'M')
        label(c,x,35,'V = '+['1,0','0,0','0,0','0,1'][j],7.8,GREY,'M')
    label(c,15,110,'Запрос',8,GREY,'R','left')
    for i in range(2):
        y=86-i*33
        label(c,15,y+8,['(2, 0)','(0, 2)'][i],8,INK,'M','left')
        for j in range(4):
            p=exp(sqrt(8)*(j==3*i))/(exp(sqrt(8))+3)
            rect(c,57+44*j,y,42,26,tone(p),4)
            label(c,78+44*j,y+9,f'{p:.3f}',8,WHITE if p>.7 else INK,'B')
        arrow(c,236,y+13,256,y+13)
        rect(c,262,y,88,26,MINT,4)
        label(c,306,y+9,['0.849  0.050','0.050  0.849'][i],9,INK,'M')
    label(c,14,12,'A = softmax(QK^T / √2)     •     Z = AV',9,BLUE,'B','left')


@panel('modShift',194)
def draw_modShift(c,w,h):
    label(c,14,173,'Тот же текст, другой портал',10,INK,'B','left')
    def x(v):return 207+55*v
    for i,source in enumerate([1,-1]):
        y=124-52*i
        cut=-(3.07*source+.03)/2.21
        label(c,12,y-2,'A  (+1)' if not i else 'B  (−1)',9,INK,'B','left')
        rect(c,x(-2.5),y-12,x(cut)-x(-2.5),24,SKY)
        rect(c,x(cut),y-12,x(2.5)-x(cut),24,MINT)
        line(c,x(cut),y-13,x(cut),y+13,INK,1.2)
        label(c,x(cut),y+16,'%.2f'%cut,8,GREY,'M')
        dot(c,x(.5),y,ORANGE,4)
        label(c,x(.5)-9,y-3,'запрос' if not i else 'уведомление',8,INK,'B','right')
    line(c,x(.5),72,x(.5),124,ORANGE,1.1,True)
    line(c,x(-2.5),46,x(2.5),46)
    for v in range(-2,3):
        line(c,x(v),42,x(v),48,GREY)
        label(c,x(v),30,v,8,INK,'M')
    label(c,207,12,'Первая координата · содержание письма',8.4,GREY,'B')


def chip(c,x,y,w,h,name,fill=SKY,col=INK,size=8.3):
    rect(c,x,y,w,h,fill,4)
    label(c,x+w/2,y+h/2-size*.34,name,size,col,'B')


@panel('modRetrieve',200)
def draw_modRetrieve(c,w,h):
    label(c,13,181,'Заранее',9,BLUE,'B','left')
    label(c,189,181,'На каждый запрос',9,TEAL,'B','left')
    line(c,169,107,169,188)
    for i in range(4):
        x=12+38*i
        chip(c,x,153,30,18,'D'+str(i+1))
        arrow(c,x+15,152,x+15,140)
    chip(c,12,117,144,22,'Энкодер справочника',BLUE,WHITE)
    chip(c,190,153,158,18,'Новая подпись',MINT)
    arrow(c,269,152,269,140)
    chip(c,190,117,158,22,'Энкодер запроса',TEAL,WHITE)
    for x in [84,269]:
        arrow(c,x,116,x,101)
    chip(c,12,77,336,23,'4 скалярных произведения   →   оставить D2, D4',WHITE)
    for x,desc in [(12,'Запрос + D2'),(190,'Запрос + D4')]:
        arrow(c,x+79,76,x+79,61)
        chip(c,x,39,158,21,desc,PEACH)
    label(c,180,21,'Кросс-энкодер читает две пары',9,ORANGE,'B')
    label(c,180,8,'D1 и D3 уже нельзя вернуть на первое место.',7.8,GREY)


@panel('modSpans',190)
def draw_modSpans(c,w,h):
    label(c,13,168,'Услуга',9,INK,'B','left')
    label(c,142,168,'Предъявлено',9,BLUE,'B','left')
    label(c,267,168,'Выплачено',9,TEAL,'B','left')
    for i,(code,bill) in enumerate([('99214','$80'),('85025','$30')]):
        y=104-78*i
        chip(c,12,y,70,24,str(i*3)+' · '+code,INK,WHITE)
        chip(c,139,y,78,24,str(i*3+1)+' · '+bill,SKY,BLUE)
        chip(c,265,y,86,24,str(i*3+2)+' · $20',MINT,TEAL)
        line(c,48,y+24,48,y+43,TEAL,1)
        line(c,48,y+43,308,y+43,TEAL,1)
        arrow(c,308,y+43,308,y+26,TEAL)
        chip(c,129,y+34,96,17,'paid',MINT,TEAL)
        arrow(c,84,y+12,136,y+12,BLUE)
        label(c,110,y+16,'billed',7,BLUE,'B')
        label(c,308,y-12,'[29, 32)' if i==0 else '[62, 65)',8,INK,'M')


@panel('modTeacher',190)
def draw_modTeacher(c,w,h):
    label(c,14,169,'Доля классов при двух температурах',10,INK,'B','left')
    for j,(name,col) in enumerate([('Итог',BLUE),('Процедура',TEAL),('Чек',ORANGE)]):
        dot(c,20+120*j,146,col,3)
        label(c,30+120*j,143,name,8.3,col,'B','left')
    for n,T in enumerate([1,3]):
        base=69+n*148
        label(c,base+42,121,'T = '+str(T),9,INK,'B')
        for i,v in enumerate([[6,4,0],[6,0,4]]):
            x=base+56*i
            y=32
            vals=[exp(vv/T) for vv in v]
            for value,col in zip(vals,[BLUE,TEAL,ORANGE]):
                dz=(value/sum(vals))*81
                rect(c,x,y,32,dz,col)
                if dz>13:
                    label(c,x+16,y+dz/2-2.5,'%.0f%%'%(value/sum(vals)*100),7.5,WHITE,'B')
                y+=dz
            label(c,x+16,17,'A' if i==0 else 'B',8,INK,'B')
    line(c,184,16,184,127)


@panel('modCalibration',205)
def draw_modCalibration(c,w,h):
    label(c,13,184,'Доля верных решений',9,INK,'B','left')
    def x(t):return 42+282*(t-.5)
    def y(t):return 39+265*(t-.5)
    for j in range(6):
        v=.5+j/10
        text='%.0f%%'%(v*100)
        line(c,x(.5),y(v),x(1),y(v))
        line(c,x(v),y(.5),x(v),y(1))
        label(c,34,y(v)-2.5,text,7.5,GREY,'R','right')
        label(c,x(v),26,text,7.5,GREY)
    line(c,x(.5),y(.5),x(1),y(1),BLUE,1,True)
    for a,b in [(.55,.55),(.65,.6),(.75,.65),(.85,.70),(.95,.9)]:
        line(c,x(a),y(a),x(a),y(b),ORANGE,1.5)
        dot(c,x(a),y(b),TEAL,3.5)
    label(c,111,113,'15 п. п.',8,ORANGE,'B')
    arrow(c,129,111,x(.85)-1,y(.775),ORANGE)
    label(c,112,10,'Уверенность модели',8,INK,'B')
    label(c,205,159,'Как читать график',9,INK,'B','left')
    line(c,206,140,224,140,BLUE,1,True)
    label(c,231,137,'Идеальная калибровка',8,GREY,'R','left')
    dot(c,215,118,TEAL,3)
    label(c,231,115,'Группа из 20 решений',8,GREY,'R','left')
    line(c,215,89,215,103,ORANGE,1.5)
    label(c,231,93,'Ошибка калибровки',8,GREY,'R','left')
    rect(c,202,18,152,56,WHITE,6)
    label(c,213,58,'При уверенности 85%',8,INK,'B','left')
    label(c,213,43,'верны 14 из 20 ответов.',8,INK,'R','left')
    label(c,213,28,'Разрыв 85% − 70% = 15 п. п.',8,ORANGE,'B','left')
