import re,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import latin
from collections import Counter
P=latin.paragraphs(); E=[]; 
for l in open(sys.argv[1],encoding='utf-8').read().split('\n'):
    if l.startswith('@u'): E.append([])
    elif l.strip() and not l.startswith('%'): E[-1].append(l)
print('kinds',Counter(r['kind'] for r in latin.rows()),'paragraphs',len(P),len(E))
EV=dict(zip('one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(),range(1,20)))|dict(zip('twenty thirty forty fifty sixty seventy eighty ninety'.split(),range(20,100,10)))
def eng(t):
    t=re.sub(r'\[\^[^\]]*\]|\{[^{}]*\}','',t).lower(); w=re.findall(r'[a-z]+|\d+',t.replace('-',' ')); out=[]; cur=None; i=0
    for x in w+['.']:
        v=EV.get(x[:-1] if x.endswith('s') and x[:-1] in('ten',) else x)
        if v is not None:
            if cur is None: cur=v
            elif cur%100==0 and cur>0 and v<100 or cur%10==0 and cur%100>=20 and v<10: cur+=v
            else: out.append(cur); cur=v
        elif x in('hundred','hundreds'): cur=(cur if cur and cur<10 else 1)*100 if cur is None or cur<10 else cur*100
        elif x in('thousand','thousands'): 
            if cur is not None: out.append(cur); cur=None
            out.append(1000)
        elif x=='and' and cur is not None and cur%100==0 and cur>0: pass
        elif x.isdigit(): out.append(int(x))
        else:
            if cur is not None: out.append(cur); cur=None
    return Counter(v for v in out if v>2)
R=dict(m=1000,d=500,c=100,l=50,x=10,v=5,i=1)
LV={'tres':3,'tria':3,'tribus':3,'trium':3,'quatuor':4,'quater':4,'quinque':5,'sex':6,'septem':7,'octo':8,'nouem':9,'decem':10,'undecim':11,'uiginti':20,'triginta':30,'quadraginta':40,'quadringinta':40,'quinquaginta':50,'sexaginta':60,'octoginta':80,'nonaginta':90,'centum':100,'cen':100,'centenos':0,'ducenti':200,'ducentos':200,'ducentis':200,'ducentorum':200,'tercenti':300,'tercentos':300,'tercentorum':300,'tercenta':300,'quadringenti':400,'quadringentos':400,'quadrigentos':400,'quadringentis':400,'quadringenta':400,'quadrigenta':400,'quingenta':500,'sexcenti':600,'sexcentis':600,'sexcenta':600,'septingenta':700,'octingenti':800,'octingentos':800,'octingenta':800,'nongenta':900,'mille':1000,'milia':1000,'millia':1000,'milium':1000,'millium':1000,'milibus':1000}
def lat(t):
    t=latin.plain(t).lower().replace('̄',''); t=t.replace('ī','ī'); t=re.sub(r'(?<=[ivxlcdm])\.(?=[ivxlcdm]+\b)','',t); out=[]; cur=None
    for x in re.findall(r"[a-zāēīōū]+|\d+",t)+['.']:
        y=x.replace('ī','i'); v=None; rom=False
        if x in LV: v=LV[x]
        elif x.isdigit(): v=int(x)
        elif re.fullmatch(r'[ivxlcdm]+',y) and y not in('di','dimidium','id','mi','m','c','l','d') or y in('c','l'):
            v=0; q=[R[c] for c in y]
            for a,b in zip(q,q[1:]+[0]): v+= -a if a<b else a
        elif y=='m': v=1000
        if v==0: continue
        if v==1000: 
            if cur is not None: out.append(cur); cur=None
            out.append(1000)
        elif v is not None:
            if cur is None: cur=v
            elif cur%100==0 and v<100 or cur%10==0 and cur%100>=20 and v<10: cur+=v
            else: out.append(cur); cur=v
        elif x=='et' and cur is not None and cur%10==0: pass
        else:
            if cur is not None: out.append(cur); cur=None
    return Counter(v for v in out if v>2)
# The English of 23 December 2026 has whole paragraphs, one line each; so the comparison goes paragraph by paragraph: numbers, page and leaf marks, and the length.
# Where the English has a number that the Latin lacks, a slip of the scribe or of the print has been put right (each such place has a note), or an ordinal is written as a number.
bad=0
for i,(p,e) in enumerate(zip(P,E),1):
    a=' '.join(latin.sentences(p['text'])); b=' '.join(e); A,B=Counter(),Counter()
    for x in latin.sentences(p['text']): A+=lat(x)
    for x in re.split(r'(?<=[.:;!?])\s+',b): B+=eng(x)
    m=set(re.findall(r'\{[pf]:[^{}]*\}',a))^set(re.findall(r'\{[pf]:[^{}]*\}',b)); g=len(re.findall(r'\{gap[^{}]*\}',a)),len(re.findall(r'\{gap[^{}]*\}',b)); r=len(b.split())/max(1,len(latin.plain(a).split()))
    if A!=B or m or g[0]!=g[1]: bad+=1; print(f'{i} Latin only {dict(A-B)} English only {dict(B-A)} marks {m or ""} gaps {g if g[0]!=g[1] else ""} words {r:.2f}')
    elif r<1.0 or r>2.0: print(f'   length {i}: {r:.2f}')
print('paragraphs compared',min(len(P),len(E)),'with a difference',bad)
