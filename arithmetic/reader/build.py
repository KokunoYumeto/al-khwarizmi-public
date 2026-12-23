"""The bilingual reader of the Latin arithmetic: python build.py  -> book/*.tex and algoritmi_la_en.pdf (pdfLaTeX, three runs)
The Latin comes from ../anchors.tsv; the English, the notes and the glossary from ../EN; the hand-written pages are in book/."""
import csv,re,os,sys,subprocess,shutil
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import latin; T=H+'/../EN'
K=latin.K; B=H+'/book'; os.makedirs(B,exist_ok=True)
read=lambda f:open(f,encoding='utf-8').read()
def tsv(f): return list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
A={r['anchor']:r for r in csv.DictReader(open(K+'/arithmetic/anchors.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
# ---- Latin paragraphs with the offset of every printed line
P=[]; page=None; fol=None
for r in latin.rows():
    k,t=r['kind'],r['text'].strip()
    if '-N' in r['anchor'] or k=='note': continue
    if r['margin']: fol=r['margin']
    if k=='centre': continue
    mark=''
    if r['printed_page']!=page: page=r['printed_page']; mark='{p:%s}'%page
    if fol:
        m=re.search(r'(\d+)\D+(recto|verso)',re.sub(r'[{}]|i:','',fol)); f='{f:%s%s}'%(m.group(1),m.group(2)[0]); fol=None
        if '|' in t: t=re.sub(r'\s*\|\s*',lambda x:('' if x.start()==0 or 'exi |' in t else ' ')+f,t,count=1)
        else: mark+=f
    if k=='indent' or not P: P.append(dict(t='',L=[],first=r['anchor']))
    q=P[-1]
    if q['t'].endswith('-'): q['t']=q['t'][:-1]
    elif q['t']: q['t']+=' '
    q['L'].append((len(q['t']),r['anchor'])); q['t']+=mark+t
def letters(t):
    """the letters and digits of a marked-up text with their positions"""
    out=[]; i=0
    while i<len(t):
        m=re.match(r'\{[pfN]:[^{}]*\}',t[i:])
        if m: i+=len(m.group(0)); continue
        m=re.match(r'\{(sc|sup|i|b):',t[i:])
        if m: i+=len(m.group(0)); continue
        c=t[i].lower().replace('ī','i')
        if c.isalnum(): out.append((c,i))
        i+=1
    return out
norm=lambda s:''.join(c for c in s.lower().replace('ī','i').replace('̄','') if c.isalnum())
N=tsv(T+'/notes.tsv'); AFTER={'T35':'Quia','T12':'ex eo numero quem diuidis','CN018':'que sunt secunda','CN019':'.xl. quoque .vi.','M01':'DIXIT algoritmi','M04':'addensque','M06':'nichil in ceteris','M07':'Etiam','M08':'uersus sinistram','CN014':'erunt .x.c.lv.','T10':'plus 1','T13':'idem iiiior','T03':'sexaginta tres','T07':'uel','CN003':'alius','T36':'viii., et','T23':'uel ergo','CN013':'xvi. minuta','T17':'plus .viii.'}
where={}; bad=[]
for n in N:
    if n['anchor'][10]=='N': where[n['id']]=(-1,0,n['anchor']); continue   # a note on one of Boncompagni's own notes
    ph=norm(AFTER.get(n['id'],n['in_print'].split('…')[0])); fr,ln=n['anchor'][:9],int(n['anchor'][-2:]); best=None
    for pi,p in enumerate(P):
        L=letters(p['t']); s=''.join(c for c,_ in L); j=s.find(ph)
        while j>=0:
            pos=L[j][1]; an=[a for o,a in p['L'] if o<=pos][-1]
            if an[:9]==fr:
                d=abs(int(an[-2:])-ln)
                if best is None or d<best[0]: best=(d,pi,L[j+len(ph)-1][1]+1,an)
            j=s.find(ph,j+1)
    if best is None: bad.append(n['id']); continue
    if best[0]>5: bad.append((n['id'],n['anchor'],best[3]))
    where[n['id']]=(best[1],best[2],best[3]); n['anchor']=best[3]
if bad: print('NOT PLACED',bad)
order=sorted(N,key=lambda n:(int(n['anchor'][6:9]),n['anchor'][10]=='N',where.get(n['id'],(99,0))[0] if n['anchor'][10]!='N' else 99,where.get(n['id'],(0,0))[1]))
num={n['id']:i for i,n in enumerate(order,1)}
for i,p in enumerate(P):
    for n in sorted((n for n in N if where.get(n['id'],(-2,))[0]==i),key=lambda n:-where[n['id']][1]):
        e=where[n['id']][1]
        while True:
            m=re.match(r'\}|[.,;:)](?!\{)|\{sup:[^{}]*\}\.?|̄',p['t'][e:])
            if not m: break
            e+=len(m.group(0))
        p['t']=p['t'][:e]+'{N:%d}'%num[n['id']]+p['t'][e:]
# ---- TeX
def bars(s):
    """letters with a bar above, as .x̄., .īx̄."""
    out='';i=0;s=s.replace('ī','ī')
    for m in re.finditer(r'((?:[a-z]̄)+)|([^̄])',s): out+='\\Br{%s}'%m.group(1).replace('̄','') if m.group(1) else m.group(2)
    return out
def esc(s): return s.replace('&','\\&').replace('%','\\%').replace('#','\\#')
def common(s): return esc(s).replace('—','---').replace('–','--')
note_it={}; note_en={}
for r in latin.rows():
    if '-N' in r['anchor']:
        f=int(r['frame'])-6; q=note_it.get(f,''); q=q[:-1] if q.endswith('-') else q+(' ' if q else ''); note_it[f]=q+r['text'].strip()
note_it={k:v.replace('-} {i:','') for k,v in note_it.items()}   # a word divided at the end of a line in italics
for l in read(K+'/arithmetic/EN/italian_en.tsv').split('\n'):
    if re.match(r'AK02-F\d+-N',l): a,e=l.split('\t'); note_en[int(a[6:9])-6]=e
note_it[23]=note_it[23].replace('{i:dicque constitues} .{sc:viii}.','{i:dicque constitues} .{sc:viii}.@M09@'); note_en[23]=note_en[23].replace('*dicque constitues .viii.*','*dicque constitues .viii.*@M09@'); assert '@M09@' in note_it[23] and '@M09@' in note_en[23]
nt=lambda s:re.sub(r'@(M\d+)@',lambda m:'\\Nt{%d}'%num[m.group(1)],s)
def italian(s): return nt(re.sub(r'\{sc:([^{}]*)\}',r'\\textsc{\1}',re.sub(r'\{i:([^{}]*)\}',r'\\emph{\1}',common(re.sub(r'^\(1\)\s*','',s)).replace('« ','«').replace(' »','»'))))
def english_note(s): return nt(re.sub(r'(?<!\w)\.([ivxlc]+)\.',r'.\\textsc{\1}.',re.sub(r'\*([^*]+)\*',r'\\emph{\1}',common(re.sub(r'^\(1\)\s*','',s)))))
def latin_tex(t):
    t=re.sub(r'\{(sc|sup|i|b|p|f|N):','{\\1\x01',t); t=re.sub(r'\s+([,;:])',r'\1',t); t=re.sub(r'([,;:])(?=[A-Za-z])',r'\1 ',t); t=re.sub(r'(?<=[a-z\}\)])\.(?=[A-Z])','. ',t); t=t.replace('\x01',':'); t=re.sub(r'(\{sc:[^{}]*\}\.)(?=[a-z])',r'\1 ',t)
    t=re.sub(r'([,;:.])(\{N:\d+\})(?=[A-Za-z])',r'\1\2 ',t); t=common(t)
    pg=latin_tex.pg
    def tag(m):
        k,v=m.group(1),m.group(2)
        if k=='p': pg[0]=int(v); return '\\Pg{%s}'%v
        return {'f':'\\LeafFirst{%s}' if v=='102r' else '\\Leaf{%s}','N':'\\Nt{%s}','sup':'\\textsuperscript{%s}','i':'\\emph{%s}','b':'\\textbf{%s}'}[k]%v if k!='sc' else '\\textsc{%s}'%bars(v)
    t=re.sub(r'(?:\.\s?){4}(?=\s|\(|$)|(?<=\s)\.{4}','\\\\Gap{} ',t); t=re.sub(r'\s+',' ',t)
    out='';last=0
    for m in re.finditer(r'\{(p|f|N|sc|sup|i|b):([^{}]*)\}|\s*\(1\)',t):
        out+=t[last:m.start()]; last=m.end()
        if m.group(1): out+=tag(m)
        else: out+='\\,\\Bn{%d}{\\Ital{%s}}'%(pg[0],italian(note_it[pg[0]])+('\\Nt{%d}'%num['CN001'] if pg[0]==1 else ''))
    return re.sub(r'([a-z])̄',r'\\Br{\1}',out+t[last:]).replace('\\Gap{} \\,','\\Gap\\,')
latin_tex.pg=[1]
def english_tex(ls):
    pg=english_tex.pg; t=' '.join(ls); t=re.sub(r'(\[\^\w+\])([,.;:]+)',r'\2\1',t); t=common(t); out='';last=0
    for m in re.finditer(r'\{(p|f):([^{}]*)\}|\[\^(\w+)\]|\s*\{(n|gap)\}|\*([^*]+)\*',t):
        out+=t[last:m.start()]; last=m.end()
        if m.group(1)=='p': pg[0]=int(m.group(2)); out+='\\Pg{%s}'%m.group(2)
        elif m.group(1)=='f': out+=('\\LeafFirst{%s}' if m.group(2)=='102r' else '\\Leaf{%s}')%m.group(2)
        elif m.group(3): out+='\\Nt{%d}'%num[m.group(3)]
        elif m.group(4)=='gap': out+=' \\Gap{}'
        elif m.group(4)=='n': out+='\\,\\Bn{%d}{%s}'%(pg[0],english_note(note_en[pg[0]]))
        else: out+='\\emph{%s}'%m.group(5)
    return (out+t[last:]).replace('\\Gap{}\\,','\\Gap\\,')
english_tex.pg=[1]
E=[]
for l in read(T+'/algoritmi_en.txt').split('\n'):
    if l.startswith('@u'): E.append([])
    elif l.strip() and not l.startswith('%'): E[-1].append(l)
assert len(E)==len(P),(len(E),len(P))
par=lambda i,x,s:'\\Unit{%s-u-%d}%s\n\n'%(x,i,s)
w=lambda f,s:open(B+'/'+f,'w',encoding='utf-8',newline='\n').write(s)
w('latin.tex','\\input{latin-head}\n'+''.join(par(i,'la',latin_tex(p['t'])) for i,p in enumerate(P,1)))
TIGHT=(13,16,17,21,22,23,24,25,26)                          # one line shorter where TeX can, so that the last footnote does not run over onto an empty page
w('english.tex','\\input{english-head}\n'+''.join(par(i,'en',english_tex(e)+(r'\looseness=-1 ' if i in TIGHT else '')) for i,e in enumerate(E,1)))
# ---- contents, notes, glossary
SEC=[(1,'Praise, and the purpose of the book','DIXIT algoritmi: laudes deo'),(3,'The nine characters; one as the root of number','Fecerunt igitur .ix. literas'),(4,'The places, and the little circle for an empty place','Inueni, inquid algorizmi'),(5,'Hundreds and thousands; carrying to the next place','Post differentiam decenorum'),
(6,'Reading a large number','Si autem fuerit numerus multus'),(8,'Addition and subtraction','Cum uolueris addere numerum super numerum'),(10,'Halving and doubling','Cum uolueris mediare aliquem numerum'),(11,'Multiplication, with the example 2326 by 214','Etiam patefeci in libro'),(13,'The proof by nines','Cum uolueris scire utrum inuenisti'),
(14,'Division','In diuisione autem pones numerum'),(15,'The example 46468 by 324','Et scito quod diuisio sit similis'),(17,'Division by one figure, and a shortening','Et si uolueris diuidere differentias plures'),(18,'Fractions of sixty, and their multiplication','Hec sunt uniuersa que necessaria sunt'),(22,'Division with fractions','Scito quare cum uolueris diuidere'),
(24,'Setting down, adding and subtracting fractions','Cum uolueris constituere numerum integrum'),(26,'Doubling and halving fractions; other fractions than sixtieths','Et cum duplare aliquem numerum')]
def first_page(i): return re.search(r'\{p:(\d+)\}',P[i]['t']) if P[i]['t'].startswith('{p:') else None
pp=[]; cur=1
for p in P:
    m=re.match(r'\{p:(\d+)\}',p['t']); pp.append(int(m.group(1)) if m else cur); q=re.findall(r'\{p:(\d+)\}',p['t']); cur=int(q[-1]) if q else cur
w('contents-rows.tex',''.join('\\CRow{%d}{%s}{%s}{%d}{}{}\n'%(u,t,re.sub(r'\.([ivx]+)\.',r'.\\textsc{\1}.',l),pp[u-1]) for u,t,l in SEC))
gl=lambda s:re.sub(r'\*([^*]+)\*',lambda m:'\\emph{%s}'%m.group(1),common(s))
num_sc=lambda s:re.sub(r'(?<![\w])\.([ivxlc]+)\.(?:or)?',r'.\\textsc{\1}.',s)
up=lambda s:re.sub(r'\^([a-z]+)\^',r'\\textsuperscript{\1}',s)
ms=lambda s:'' if not s else '\\MsSame' if s=='the same' else '\\MsHas{%s}'%up(num_sc(common(s))).replace('…','\\ldots{}')
rows=''
for n in order:
    f=int(n['anchor'][6:9])-6; k=num[n['id']]; it=n['anchor'][10]=='N'
    rows+='\\NRow{%d}{%s}{%s}{%s}{%s}{%s}\n'%(k,'p.~%d, %s'%(f,'note' if it else 'l.~%d'%int(n['anchor'][-2:])),up(num_sc(common(n['in_print']))).replace('…','\\ldots{}').replace('+',''),ms(n['in_manuscript']),up(num_sc(gl(n['note']))),
      '\\Go{la-n-%d}{Latin \\PageFor{la-n-%d}}'%(k,k)+('' if n['id'] in('CN001','CN003') else '\\\\\\Go{en-n-%d}{Engl. \\PageFor{en-n-%d}}'%(k,k)))
w('notes-rows.tex',rows)
sd=['p.~%s, l.~%s & \\LA{%s} & \\LA{%s}'%(d['page'],d['line'],common(d['in_print']),common(d['in_manuscript'])) for d in tsv(T+'/small_differences.tsv')]; hf=(len(sd)+1)//2
w('small-rows.tex',''.join('%s & %s \\\\\n'%(sd[i],sd[i+hf] if i+hf<len(sd) else ' & & ') for i in range(hf)))
G=sorted(tsv(T+'/glossary.tsv'),key=lambda g:norm(g['latin']))
w('glossary-rows.tex',''.join('\\GRow{%s}{%s}{%s}{%s}{%s}{}\n'%(num_sc(gl(g['latin'])),gl(g['english']),g['page'],num_sc(gl(g['remark'] or '')),(('\\Go{w-%s}{%s}, '%(g['ref'],g['ref'])+gl(g['locus'])) if g['ref'] else 'usage of this text')) for g in G))
print('paragraphs',len(P),'notes',len(N),'glossary',len(G))
if '--tex' not in sys.argv:
    for i in range(3): r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','main.tex'],cwd=B,capture_output=True,text=True,encoding='utf-8',errors='replace')
    log=read(B+'/main.log') if os.path.exists(B+'/main.log') else ''
    print('exit',r.returncode,re.findall(r'Output written.*',log)); print('\n'.join(re.findall(r'^!.*|^l\.\d+.*',log,re.M)[:8])); print('overfull',len(re.findall('Overfull .hbox',log)),re.findall(r'Overfull \\hbox \(([\d.]+)pt[^\n]*',log)[:12],'missing',len(re.findall('Missing character',log)),'undefined',re.findall(r'(?:name\{[^}]*\}|undefined[^\n]*)',log)[:5])
    if r.returncode==0: shutil.move(B+'/main.pdf',H+'/algoritmi_la_en.pdf')
