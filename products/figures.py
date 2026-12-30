"""Original diagrams for the Language in Product part of the Russian NLU book."""
from figure_label import draw_label
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from math import hypot, sin

ink = "#102238"
plum = "#6C3987"
jade = "#00685C"
rose = "#A43F29"
mist = "#EFEBF6"
mint = "#D8F0E8"
peach = "#FFDFCB"
paper = "#F6F6F8"
grey = "#526577"
white = "#FFFFFF"


def label(c,x,y,s,font="R",size=8,color=ink,align="left"):
    draw_label(c,x,y,s,font=font,size=size,color=color,align=align)


def box(c,x,y,w,h,color=paper,r=5):
    c.setFillColor(HexColor(color))
    c.roundRect(x,y,w,h,min(r,h/2,w/2),fill=1,stroke=0)

def line(c,x,y,xx,yy,color=grey,weight=.85):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(weight)
    c.line(x,y,xx,yy)

def path(c,points,color=jade,arrow=True):
    for p,q in zip(points,points[1:]):
        line(c,*p,*q,color,1.2)
    if arrow:
        (x,y),(xx,yy)=points[-2:]
        dist=hypot(xx-x,yy-y)
        dx,dy=(xx-x)/dist,(yy-y)/dist
        for sign in [-1,1]:
            line(c,xx,yy,xx-4*dx+sign*dy*2.6,yy-4*dy-sign*dx*2.6,color,1.2)

def node(c,x,y,w,h,s,color=mist,fg=plum):
    box(c,x,y,w,h,color)
    assert stringWidth(s,"B",8)<w-3,s
    label(c,x+w/2,y+h/2-3,s,"B",8,fg,"center")

def dot(c,x,y,color=jade,r=3):
    c.setFillColor(HexColor(color))
    c.circle(x,y,r,fill=1,stroke=0)

def draw_prodmidnight(c,w,h):
    box(c,0,0,w,h)
    label(c,13,h-18,"Один момент, два календаря","B",11)
    label(c,w-12,h-18,"15.11.2026  •  UTC","M",8,grey,"right")
    x=lambda v:76+39*(v-18)
    for hour in range(18,26):
        label(c,x(hour),h-39,"%02d"% (hour%24),"M",7,grey,"center")
        line(c,x(hour),h-43,x(hour),32,"#D3D9DF",.6)
    for row,(city,switch,stamp) in enumerate([("Белград",23,"22:15"),("Тбилиси",20,"01:15")]):
        y=h-79-46*row
        label(c,11,y+12,city,"B",8)
        for left,right,caption,bg,fg in [(18,switch,"15 ноя",mist,plum),(switch,25,"16 ноя",mint,jade)]:
            box(c,x(left),y,x(right)-x(left),30,bg,0)
            label(c,x(left)+6 if left!=20 else x(right)-45,y+12,caption,"B",8,fg)
        line(c,x(switch),y-3,x(switch),y+33,ink,1.2)
        tx=x(21.25)
        box(c,tx-15,y+6,30,18,ink)
        label(c,tx,y+12,stamp,"B",8,white,"center")
    line(c,tx,h-73,tx,h-101,ink,1.3)
    label(c,tx,13,"Сообщение отправлено в 21:15 UTC","B",8,ink,"center")

def draw_proddialog(c,w,h):
    box(c,0,0,w,h)
    label(c,12,183,"Черновик","B",10,plum)
    label(c,12,114,"Согласие","B",10,plum)
    label(c,12,47,"Исполнение","B",10,plum)
    node(c,96,155,104,34,"Четверг, 14:00")
    node(c,239,155,111,34,"Четверг, 15:00")
    path(c,[(200,172),(239,172)],plum)
    label(c,220,180,"правка","R",7,grey,"center")
    path(c,[(148,155),(148,128)],grey)
    path(c,[(295,155),(295,128)],grey)
    node(c,96,94,104,34,"Да для v1",peach,rose)
    node(c,239,94,111,34,"Да для v2",mint,jade)
    path(c,[(148,94),(148,68)],rose)
    path(c,[(295,94),(295,68)])
    node(c,96,34,104,34,"Показать v2",peach,rose)
    node(c,239,34,111,34,"В очередь",jade,white)
    label(c,146,16,"v1 уже устарела","R",8,rose,"center")
    label(c,295,16,"v2 совпадает","R",8,jade,"center")
    for y,s in [(157,"одна встреча"),(87,"один ответ"),(24,"два исхода")]:
        label(c,12,y,s,"R",7.5,grey)

def draw_prodgrammar(c,w,h):
    box(c,0,0,w,h)
    label(c,12,h-18,"Проверка токенов после cre","B",11)
    node(c,12,75,63,30,"cre",plum,white)
    for y,t,tail,bg,fg in [(126,"ate","create",mint,jade),(75,"ate!","create!",peach,rose),(24,"m","crem",peach,rose)]:
        path(c,[(75,90),(91,90),(91,y+15),(110,y+15)],fg)
        node(c,110,y,50,30,t,bg,fg)
        path(c,[(160,y+15),(182,y+15)],fg)
        node(c,182,y,68,30,tail,bg,fg)
        verdict={126:"Можно завершить",75:"Лишний знак",24:"Нет префикса"}
        label(c,260,y+12,verdict[y],"B",8,fg)
    label(c,12,12,"Пробуем каждый токен как единое продолжение.","R",8,grey)

def draw_prodpatch(c,w,h):
    box(c,0,0,w,h)
    label(c,14,h-20,"Один исходник, две допустимые замены","B",10)
    text="ещё  ещё"
    for i,t in enumerate(text):
        x=70+28*i
        label(c,x+13,130,str(i),"M",8,grey,"center")
        box(c,x,96,26,26,peach if t==" " else mist,3)
        label(c,x+13,104,t if t!=" " else "·","M",14,ink,"center")
    for y,a,b,s,fg in [(87,3,5,"[3, 5)   два пробела → один",rose),(51,0,8,"[0, 8)   повтор → ещё",plum)]:
        left=70+28*a
        right=68+28*b
        path(c,[(left,y+5),(left,y),(right,y),(right,y+5)],fg,False)
        label(c,182,y-14,s,"B",8,fg,"center")
    label(c,182,13,"Смещения отсчитываются до применения изменений.","R",8,grey,"center")

def draw_prodvoice(c,w,h):
    box(c,0,0,w,h)
    label(c,13,h-20,"Пересмотр одной реплики","B",11)
    for i in range(156):
        gain=abs(sin(i/9)*envelope(i)) if i not in range(66,80) else .04
        line(c,22+2*i,157-gain*17,22+2*i,157+gain*17,plum,1.1)
    path(c,[(20,131),(345,131)],grey)
    for x,y,title,txt,bg,fg in [(42,103,"v1","включай проектор",mist,plum),(139,62,"v3","не включай проектор",mint,jade),(263,21,"сегмент 2","включи свет",mint,jade)]:
        line(c,x,131,x,y+21,fg)
        dot(c,x,131,fg)
        box(c,x-12,y-5,114 if x!=263 else 102,27,bg)
        label(c,x-6,y+5,txt,"B",8,fg)
        label(c,x-17,y+5,title,"B",7,fg,"right")
    label(c,14,11,"Изменение устройства ждёт целой команды.","R",8,ink)

def envelope(i):
    return .35+.65*abs(sin(2.8*i))

def draw_prodentity(c,w,h):
    box(c,0,0,w,h)
    for x,s in [(53,"Написание"),(175,"Ключ поиска"),(301,"Профиль")]:
        label(c,x,h-18,s,"B",9,ink,"center")
    for y,s in [(118,"Đorđe"),(69,"Ђорђе"),(20,"Djordje")]:
        node(c,12,y,82,30,s)
        path(c,[(94,y+15),(112,y+15),(112,84),(130,84)],plum)
    node(c,130,69,90,30,"djordje",ink,white)
    for y,title,team in [(101,"Đorđe Ilić","#7  •  Canvas"),(25,"Đorđe Jović","#9  •  Infra")]:
        path(c,[(220,84),(239,84),(239,y+22),(254,y+22)],jade)
        box(c,254,y,98,44,mint)
        label(c,303,y+26,title,"B",9,jade,"center")
        label(c,303,y+11,team,"R",8,jade,"center")

def draw_prodtable(c,w,h):
    box(c,0,0,w,h)
    label(c,12,h-20,"Страница в координатах OCR","B",10)
    label(c,350,h-20,"ось y  ↓","M",8,grey,"right")
    y=lambda v: h-26-v*1.07
    box(c,13,y(125),340,105,white)
    box(c,236,y(125),81,105,mist,0)
    label(c,33,y(27),"Procedure","B",8)
    label(c,277,y(27),"Paid","B",8,plum,"center")
    for yc,code,amount in [(48,"99214","36.92"),(78,"85025","20.00"),(108,"99211",None)]:
        cy=y(yc)
        line(c,16,cy,350,cy,"#B5BCCB")
        node(c,25,cy-10,56,20,code,ink,white)
        label(c,95,cy+4,"y = "+str(yc),"M",7.5,grey)
        if amount:
            dy=-1.6 if yc==48 else .5
            node(c,248,cy+dy-10,56,20,amount,mint,jade)
        else:
            node(c,243,cy-10,66,20,"пропуск",peach,rose)
    label(c,14,10,"Начало координат в левом верхнем углу страницы.","R",8,grey)

def draw_prodagree(c,w,h):
    box(c,0,0,w,h)
    for x,title,counts in [(24,"Поровну",(45,5,5,45)),(202,"Редкое «да»",(1,5,5,89))]:
        a,b,d,e=counts
        n=sum(counts)
        chance=((a+b)*(a+d)+(d+e)*(b+e))/n**2
        kappa=((a+e)/n-chance)/(1-chance)
        cap=f"κ ≈ {kappa:.3f}".replace(".",",")
        label(c,x+73,h-18,title,"B",10,ink,"center")
        label(c,x+78,h-36,"Второй эксперт","R",8,grey,"center")
        for i,s in enumerate(["да","нет"]):
            label(c,x+50+i*55,h-49,s,"B",8,ink,"center")
            label(c,x+18,h-72-35*i,s,"B",8,ink,"right")
        for i,v in enumerate(counts):
            left=x+24+55*(i%2)
            bottom=h-85-35*(i//2)
            ok=i in [0,3]
            node(c,left,bottom,52,32,str(v),mint if ok else peach,jade if ok else rose)
        label(c,x+77,25,cap,"B",9,plum,"center")
    label(c,183,8,"По строкам — ответы первого эксперта.","R",7.6,grey,"center")

def draw_prodfunnel(c,w,h):
    box(c,0,0,w,h)
    rows=[("Страницы",1000),("Блок исполнителя",820),("Найдено имя",790),("Есть кандидат",760),("Подтверждён",730),("Принял трекер",700)]
    label(c,12,h-17,"Что осталось к каждому шагу","B",10)
    label(c,352,h-17,"разница","R",8,grey,"right")
    for i,(s,n) in enumerate(rows):
        y=h-44-24*i
        label(c,12,y+5,s,"R",8,ink)
        box(c,116,y,192,17,"#E3E5EC",3)
        box(c,116,y,n*.192,17,plum if i<2 else jade,3)
        label(c,109+n*.192,y+5,str(n),"B",8,white,"right")
        loss=str(n-rows[i-1][1]) if i else "—"
        label(c,347,y+5,loss,"M",8,grey if i==1 else rose,"right")
    label(c,12,9,"Нужное поле отсутствует у 180 из 1000 страниц.","R",8,grey)

FIGS={
    "prodmidnight":(166,draw_prodmidnight),
    "proddialog":(207,draw_proddialog),
    "prodgrammar":(190,draw_prodgrammar),
    "prodpatch":(174,draw_prodpatch),
    "prodvoice":(205,draw_prodvoice),
    "prodentity":(182,draw_prodentity),
    "prodtable":(187,draw_prodtable),
    "prodagree":(163,draw_prodagree),
    "prodfunnel":(192,draw_prodfunnel),
}
