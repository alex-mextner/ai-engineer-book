from pathlib import Path
import book_lib
from book_lib import *
book_lib.LINKS=True
HERE=Path(__file__).resolve().parent
from book_stats import wilson
def pipe(c,w,h):
    c.setFont('B',9); c.setFillColor(TEAL); c.drawString(0,h-10,'Заранее'); c.setFillColor(BLUE); c.drawString(0,h-88,'На каждый вопрос')
    bw=(w-3*26)/4
    for i,(t,s) in enumerate((('Документы','письма, код, чаты'),('Нарезка','куски'),('Эмбеддер','вектор на кусок'),('Индекс','векторы и слова'))):
        node(c,i*(bw+26),h-66,bw,44,t,TEAL,s); i<3 and arrow(c,i*(bw+26)+bw+3,h-44,(i+1)*(bw+26)-3,h-44)
    bw=(w-4*20)/5
    for i,(t,s,k) in enumerate((('Вопрос','',GREY),('Поиск','50 кандидатов',BLUE),('Реранкер','лучшие 5',BLUE),('LLM','вопрос + куски',PU),('Ответ','со ссылками',GR))):
        node(c,i*(bw+20),h-144,bw,44,t,k,s or None); i<4 and arrow(c,i*(bw+20)+bw+2,h-122,(i+1)*(bw+20)-2,h-122)
def ragas(c,w,h):
    q=(0,h/2-20); 
    node(c,w/2-55,h-44,110,38,'Вопрос',GREY); node(c,0,20,120,38,'Найденный\nтекст',BLUE); node(c,w-120,20,120,38,'Ответ',PU); node(c,w/2-55,-0+20,110,38,'Эталон',GR)
    arrow(c,w-120+20,60,w/2+58,h-34,OR); arrow(c,60,60,w/2-58,h-34,TEAL)
    c.setFont('B',8.6); c.setFillColor(OR); c.drawString(w-118,h-30,'answer relevancy'); c.drawString(w-118,h-42,'ответ о том ли?')
    c.setFillColor(TEAL); c.drawString(8,h-30,'context precision'); c.drawString(8,h-42,'полезное ли сверху?')
    arrow(c,w/2-57,39,123,39,GR); c.setFillColor(GR); c.drawString(126,64,'context recall: всё ли нашли?')
    c.setStrokeColor(PU); c.setLineWidth(1.4); c.line(w-60,20,w-60,8); c.line(w-60,8,60,8); arrow(c,60,8,60,18,PU); c.setFillColor(PU); c.drawCentredString(w/2,-3,'faithfulness: следует ли ответ из найденного?')
def evalpipe(c,w,h):
    bw=(w-4*20)/5
    for i,(t,s,k) in enumerate((('Задача','вход и критерий',GREY),('Прогоны','k попыток',BLUE),('Транскрипт\nи исход',None,TEAL),('Оценщики','код, LLM, человек',PU),('Метрика','с интервалом',GR))):
        node(c,i*(bw+20),h-54,bw,46,t,k,s,8.6); i<4 and arrow(c,i*(bw+20)+bw+2,h-31,(i+1)*(bw+20)-2,h-31)
    c.setStrokeColor(OR); c.setLineWidth(1.4); x=w-bw/2; c.line(x,h-56,x,14); c.line(x,14,bw/2,14); arrow(c,bw/2,14,bw/2,h-57,OR); c.setFillColor(OR); c.setFont('B',7.6); c.drawCentredString(w/2,19,'читаем провалы, чиним систему или оценщик, добавляем задачи')
def pr(c,w,h):
    x0,y0,ww,hh=60,30,w-120,h-45; c.setStrokeColor(GREY); c.setLineWidth(1); c.line(x0,y0,x0+ww,y0); c.line(x0,y0,x0,y0+hh)
    p=c.beginPath(); pts=[(t/40,1-(t/40)**3.2*.75) for t in range(41)]
    p.moveTo(x0,y0+hh*pts[0][1])
    for a,b in pts[1:]: p.lineTo(x0+ww*a,y0+hh*b)
    c.setStrokeColor(BLUE); c.setLineWidth(2.6); c.drawPath(p)
    for a,t,k in ((.35,'строгий порог: мало находок, почти без шума',GR),(.9,'мягкий порог: почти всё, много шума',OR)):
        b=1-a**3.2*.75; X_,Y=x0+ww*a,y0+hh*b; c.setFillColor(k); c.circle(X_,Y,5,0,1); c.setFont('B',8.6)
        (c.drawString if a<.5 else c.drawRightString)(x0+14 if a<.5 else X_-6,y0+hh*.62 if a<.5 else y0+hh*.12,t)
    c.setFillColor(TXT); c.setFont('R',9); c.drawCentredString(x0+ww/2,12,'полнота (recall)'); c.saveState(); c.translate(44,y0+hh/2); c.rotate(90); c.drawCentredString(0,0,'точность'); c.restoreState()
def trio(c,w,h):
    for x,y,t,k in ((w/2-58,h-66,'Приватные\nданные',BLUE),(w/2-118,h-150,'Недоверенный\nтекст',OR),(w/2+2,h-150,'Канал\nнаружу',PU)):
        c.saveState(); c.setFillAlpha(.8); c.setFillColor(k); c.circle(x+58,y+8,62,0,1); c.restoreState()
        c.setFillColor(X('#FFFFFF')); c.setFont('B',9)
        dx={BLUE:0,OR:-14,PU:14}[k]; dy=22 if k==BLUE else -6
        for i,l in enumerate(t.split('\n')): c.drawCentredString(x+58+dx,y+8+dy-i*11,l)
    c.setFillColor(X('#C62828')); c.circle(w/2,h-108,19,0,1); c.setFillColor(X('#FFFFFF')); c.setFont('B',8); c.drawCentredString(w/2,h-111,'утечка')
figs=dict(pipe=Fig(150,pipe),ragas=Fig(158,ragas),evalpipe=Fig(100,evalpipe),pr=Fig(175,pr),trio=Fig(215,trio),
 recall=bars([('Было: совпадение слов',4,X('#C62828')),('Слова без порога',15,OR),('Слова + смысл (RRF)',37,X('#F9A825')),('Только смысл (bge-m3)',41,BLUE),('Смысл + реранкер',52,GR)],150))
def vec(c,w,h):
    import math
    ox,oy=w/2-60,26; c.setStrokeColor(X('#DEE2E6')); c.setLineWidth(1); c.line(ox-60,oy,ox+230,oy); c.line(ox,oy-14,ox,h-6)
    for a,l,t,k in ((62,120,'кот',TEAL),(50,140,'котёнок',BLUE),(-4+10,170,'счёт за воду',OR)):
        x,y=ox+l*math.cos(math.radians(a)),oy+l*math.sin(math.radians(a)); arrow(c,ox,oy,x,y,k); c.setFillColor(k); c.setFont('B',9.5); (c.drawRightString if a==62 else c.drawString)(x-6 if a==62 else x+8,y+2,t)
    c.setStrokeColor(GREY); c.arc(ox-46,oy-46,ox+46,oy+46,50,12); c.arc(ox-80,oy-80,ox+80,oy+80,6,44); c.setFillColor(GREY); c.setFont('I',8.4); c.drawString(ox+86,oy+44,'большой угол: темы разные')
def emb(c,w,h):
    c.setFillColor(X('#F8F9FA')); c.roundRect(0,0,w,h,8,0,1)
    for x,y,t,k in ((.12,.78,'взять отпуск',TEAL),(.2,.62,'больничный лист',TEAL),(.1,.5,'отгул за дежурство',TEAL),(.58,.84,'откат релиза',BLUE),(.68,.68,'упал сервер',BLUE),(.6,.55,'дежурный инженер',BLUE),(.34,.2,'счёт клиенту',OR),(.5,.1,'возврат денег',OR)):
        c.setFillColor(k); c.circle(w*x,h*y,4.5,0,1); c.setFillColor(TXT); c.setFont('R',8.6); c.drawString(w*x+9,h*y-3,t)
    c.setFillColor(X('#C62828')); c.circle(w*.27,h*.72,6,0,1); c.setFont('B',9); c.drawString(w*.27+10,h*.72-3,'вопрос: «я заболел»'); c.setStrokeColor(X('#C62828')); c.setDash(3,3); c.line(w*.27,h*.72,w*.2,h*.62); c.setDash()
def water(c,w,h):
    c.setFont('R',8.6); lw=108; sc=(w-lw-40)/3700
    for i,(t,a,d,k) in enumerate((('запрос целиком',0,3700,GREY),('поиск по базе',0,180,BLUE),('реранкер',180,120,BLUE),('модель: решить',300,900,PU),('инструмент',1200,400,TEAL),('модель: ответить',1600,2100,PU))):
        y=h-20-i*20; c.setFillColor(TXT); c.drawRightString(lw-8,y+2,t); c.setFillColor(k); c.roundRect(lw+a*sc,y-2,max(3,d*sc),13,2,0,1); c.setFillColor(GREY); c.drawString(lw+(a+d)*sc+4,y+2,str(d))
figs.update(vec=Fig(165,vec),emb=Fig(190,emb),water=Fig(132,water))
RED=X('#C62828'); YE=X('#F9A825')
P=[('Начало',[(0,'Кто такой ИИ-инженер','Чем занимается и чем отличается от соседей',BLUE,'00-ai-engineer')]),
('Часть I. Фундамент',[(1,'Python для ИИ-инженера','Типы, async, NumPy, тесты',TEAL,'01-python'),(2,'Математика на пальцах','Векторы, вероятности, градиент',TEAL,'02-math'),(3,'Классический ML','Когда нейросеть не нужна',TEAL,'03-classic-ml'),(4,'Нейросети','Слои, ошибка, обратный проход',TEAL,'04-neural-networks')]),
('Часть II. Языковые модели',[(5,'Трансформер','Токены, внимание и модель с нуля',PU,'05-transformer'),(6,'Как учат LLM','От чтения интернета до собеседника',PU,'06-training-llm'),(7,'Инференс','Куда уходят время, память и деньги',PU,'07-inference'),(8,'Промпты и инструменты','Как говорить с моделью из кода',PU,'08-prompts-and-tools')]),
('Часть III. Приложения',[(9,'Эмбеддинги и векторные базы','Как искать по смыслу быстро',BLUE,'09-embeddings'),(10,'RAG и поиск','Как дать модели знания, которых у неё нет',BLUE,'10-rag'),(11,'Агенты','Циклы, память, MCP, LangGraph',BLUE,'11-agents'),(12,'Evals','Как понять, что стало лучше, а не показалось',BLUE,'12-evals'),(13,'Наблюдаемость','LangSmith, Langfuse и чтение трейсов',BLUE,'13-observability'),(14,'Red teaming','Как ломать свою систему раньше других',RED,'14-red-teaming')]),
('Часть IV. Свои модели',[(15,'Fine-tuning','LoRA и QLoRA на практике',OR,'15-fine-tuning'),(16,'Дистилляция','Большая модель учит маленькую',OR,'16-distillation'),(17,'Выбор модели','Уровни, каскады, шлюзы',OR,'17-model-choice')]),
('Часть V. Прод и карьера',[(18,'Прод','Стоимость, задержка, надёжность',GR,'18-production'),(19,'Сто вопросов собеседования','С короткими ответами',GR,'19-interview-questions')]),
('Часть VI. Большие системы',[(20,'Данные и коннекторы','Забрать новое, не потерять старое',TEAL,'20-data-and-connectors'),(21,'Память компании','Факты с датой и источником',TEAL,'21-company-memory'),(22,'Доступ и удаление','Чтобы помощник не рассказал лишнего',TEAL,'22-access-and-deletion'),(23,'Агент, который переживает сбой','Повторы, журнал шагов, один или несколько',TEAL,'23-durable-agents'),(24,'Голос, картинки, документы','Когда знания лежат не в тексте',TEAL,'24-voice-images-documents'),(25,'Проектирование на собеседовании','Четыре задачи с расчётами',TEAL,'25-system-design'),(26,'Люди, деньги, доверие','Разговоры, в которых нет кода',TEAL,'26-people-and-money'),(27,'Эксперименты и data science','A/B-тест, причина, дрейф',TEAL,'27-experiments'),(28,'Рынок в декабре 2026','Что просят, спрашивают и о чём спорят',TEAL,'28-market-2026')]),
('Часть VII. Практикум',[(29,'Проект: поиск с правами','BM25, векторы, RRF и тест на утечки',RED,'29-project-search'),(30,'Проект: свой eval-фреймворк','Прогоны, кэш, интервалы, сравнение',RED,'30-project-evals'),(31,'Проект: LoRA своими руками','Дообучить, забыть, починить, слить',RED,'31-project-lora'),(32,'Проект: агент под атакой','Инъекция, политика, красная команда',RED,'32-project-agent-security'),(33,'Проект: каскад с порогом','Сэкономить и не потерять нужное',RED,'33-project-cascade')]),
('Справочник',[(34,'Справочник','Глоссарий, шпаргалки, ответы',GREY,'34-reference')])]
# NLU extension
P.append(('Часть VIII. Понимание текста',[(35,'От текста к фактам','Почему одинаковые суммы могут скрывать ошибку',TEAL,'35-nlu'),(36,'Что теряется при копировании','Кодировки, координаты, токены',TEAL,'36-nlu'),(37,'Поиск тысяч фраз за проход','Бор и автомат Ахо — Корасик',TEAL,'37-nlu'),(38,'Опечатки и подтверждение полей','Триграммы, Левенштейн, обратный путь',TEAL,'38-nlu'),(39,'Намерения и аргументы','От TF-IDF к контекстным энкодерам',TEAL,'39-nlu'),(40,'Как работает Витерби','Динамическое программирование на словах',TEAL,'40-nlu'),(41,'Как обучить CRF','Функция потерь и градиенты',TEAL,'41-nlu'),(42,'Как проверять понимание','Разметка, эксперименты, стоимость ошибок',TEAL,'42-nlu'),(43,'Сборка и выпуск каскада','Сроки, инструменты и проверка ответа',TEAL,'43-nlu')]))
def partpage(t,chs,col):
    def f(c,w,h):
        c.setFillColor(DARK); c.roundRect(0,0,w,h,10,0,1); c.saveState(); q=c.beginPath(); q.roundRect(0,0,w,h,10); c.clipPath(q,0,0); c.setFillColor(col)
        for i,(x,y,r) in enumerate(((w,h,190),(w-90,h-60,110),(20,30,130),(w*.6,0,80))): c.setFillAlpha(.13+.04*i); c.circle(x,y,r,0,1)
        c.restoreState(); a,_,n=t.partition('. '); c.setFillColor(col); c.setFont('B',14); c.drawString(28,h-150,a); c.setFillColor(X('#FFFFFF')); c.setFont('B',28); c.drawString(28,h-190,n); y=h-250
        for ch in chs: c.setFillColor(col); c.setFont('B',12); c.drawRightString(50,y,str(ch[0])); c.setFillColor(X('#E6EDF3')); c.setFont('R',12); c.drawString(62,y,ch[1]); y-=26
    return Fig(H-4*cm,f)
class Cover(Flowable):
    def wrap(s,*a): return W,H
    def draw(s):
        import math,random
        c=s.canv; c.setFillColor(X('#0B1020')); c.rect(0,0,W,H,0,1); r=random.Random(7); cols=[TEAL,BLUE,PU,OR,GR]
        L=[[(62+i*86,H-80-j*(260/(n-1))) for j in range(n)] for i,n in enumerate((4,6,7,6,3))]
        c.setLineWidth(.6)
        for a,b in zip(L,L[1:]):
            for p in a:
                for q in b: c.setStrokeColor(r.choice(cols)); c.setStrokeAlpha(r.uniform(.1,.6)); c.line(*p,*q)
        c.setStrokeAlpha(1)
        for i,l in enumerate(L):
            for p in l: c.setFillColor(cols[i]); c.circle(*p,9,0,1); c.setFillColor(X('#FFFFFF')); c.circle(*p,3.2,0,1)
        c.setFillColor(X('#FFFFFF')); c.setFont('B',33); c.drawString(ML,H*.37,'Настольная книга'); c.drawString(ML,H*.31,'ИИ-инженера')
        c.setFont('R',11.5); c.setFillColor(X('#B0BEC5')); c.drawString(ML,H*.255,'От первого вектора до агентов в проде:'); c.drawString(ML,H*.23,'ML, LLM, RAG, evals, fine-tuning, память компании')
        c.setFillColor(OR); c.roundRect(ML,H*.15,278,28,6,0,1); c.setFillColor(X('#FFFFFF')); c.setFont('B',11.5); c.drawString(ML+14,H*.15+9,'Сто вопросов собеседования внутри')
        c.setFillColor(X('#B0BEC5')); c.setFont('R',10); c.drawString(ML,H*.09,'Alex Mextner. Декабрь 2026'); c.setFont('R',8.5); c.drawString(ML,H*.09-15,'github.com/alex-mextner/ai-engineer-book · CC BY-SA 4.0')
class Doc(BaseDocTemplate):
    def afterFlowable(s,f):
        if isinstance(f,Anchor): s.notify('TOCEntry',(f.lvl,f.t,s.page,f.key))
def head(c,d):
    c.setStrokeColor(X('#DEE2E6')); c.line(ML,H-1.4*cm,W-ML,H-1.4*cm); c.setFont('R',8); c.setFillColor(GREY); c.drawString(ML,H-1.2*cm,'Настольная книга ИИ-инженера'); c.drawRightString(W-ML,H-1.2*cm,str(d.page))
def story():
    A=[NextPageTemplate('main'),Cover(),PageBreak()]; toc=TableOfContents(); toc.levelStyles=[st('t0','B',11,BLUE,15,8,2),st('t1','B',9.2,TXT,13,3,1,leftIndent=10),st('t2','R',8.2,GREY,11,0,0,leftIndent=22)]
    A+=[Paragraph('Оглавление',S['h2']),toc]
    for part,chs in P:
        if len(chs)>1: A+=[PageBreak(),Anchor(part,0),partpage(part,chs,chs[0][3])]
        for n,t,s,col,f in chs:
            NS.clear(); A+=[PageBreak(),Anchor(f'{n}. {t}' if n else t,0 if n==0 else 1),banner(n,t,s,col) if n else banner('первая',t,s,col),Spacer(1,12)]+[x if not(isinstance(x,Anchor)) else Anchor(x.t,1 if n==0 else 2) for x in parse(open(HERE/'chapters'/(f+'.txt'),encoding='utf-8').read(),figs)]
    out=[]; i=0
    while i<len(A):
        x=A[i]
        if getattr(getattr(x,'style',None),'name','') in ('h2','h3') and i+1<len(A) and isinstance(A[i+1],KeepTogether):
            nx=A[i+1]; an=[out.pop()] if out and isinstance(out[-1],Anchor) else []
            out.append(KeepTogether(an+[x]+list(nx._content))); i+=2; continue
        out.append(x); i+=1
    return out
d=Doc('ai-engineer-handbook-ru.pdf',pagesize=(W,H),title='Настольная книга ИИ-инженера',author='Alex Mextner')
d.addPageTemplates([PageTemplate('cover',[Frame(0,0,W,H,0,0,0,0)]),PageTemplate('main',[Frame(ML,1.6*cm,CW,H-3.6*cm,0,0,0,0)],onPage=head)])
d.multiBuild(story())
