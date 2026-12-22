"""check_notes.py : every equation of Rosen's notes (notes.txt) computed exactly, with the values that the note itself arrives at"""
import re,sys; from pathlib import Path; from sympy import Rational,sqrt,Symbol,simplify,sympify,nsimplify
N=[]; cur=None
for l in (Path(__file__).parent/'notes.txt').read_text(encoding='utf-8').split('\n'):
    if l.startswith('%') or not l: continue
    m=re.match(r'@n (\w+) (\S)',l)
    if m: cur=[int(m[1]) if m[1].isdigit() else 0,m[2],[]]; N.append(cur); continue
    cur[2].append(l)
X={(136,'*'):'s=100 d=10 x=135/4',(142,'*'):'a=300 A=300 x=120',(143,'*'):'a=300 A=400 E=10 M=20 x=108',(146,'*'):'a=300 b=500 A=400 x=340/3',(149,'*'):'a=300 b=300 A=500 x=1400/11',(150,'*'):'a=300 u=200 A=300 x=80',
 (152,'*'):'a=300 u=500 A=1000 M=200 x=80',(154,'*'):'a=500 u=600 A=1750 E=200 M=300 x=300',(156,'*'):'a=300 A=300 D=300 x=200',(157,'*'):'a=300 A=500 D=300 x=14300/68',(161,'*'):'a=500 b=100 A=100 x=2000/31',(163,'*'):'a=500 b=100 A=100 x=8000/109',
 (164,'*'):'a=300 A=100 x=120',(165,'*'):'a=300 A=100 x=90',(166,'*'):'a=300 A=100 x=1200/11',(167,'*'):'a=300 A=100 x=75',(168,'*'):'a=300 A=100 x=48',(169,'*'):'a=300 A=100 x=102 y=21',(172,'*'):'m=5/2 p=5/9 q=4/9 a=20',(159,'*'):'a=500 b=100 A=100 x=125',
 (138,'*'):'s=120 c=10 d=10 x=350/17',(125,'*'):'v=362 D=362',(48,'†'):'m=7 n=3 r=2 x=4/8'}
G={'alpha':'A','delta':'D','varepsilon':'E','mu':'M'}
def conv(t):
    t=t.replace('&','').replace('\\,','').replace('\\ ','').replace('\\left','').replace('\\right','').replace('\\cdot','*').replace('\\times','*').replace('\\acute a','u').replace('…','').replace('$','')
    t=re.sub(r'\[\[(.*?)//(.*?)\]\]',r'((\1)/(\2))',t)
    for g,k in G.items(): t=t.replace('\\'+g,k)
    t=re.sub(r'(?<![\w>)\]}^])(\d+)<(\d+)/(\d+)>',r'(\1+\2/\3)',t); t=re.sub(r'(?<=[=+\-*(\[ ])(\d+)<(\d+)/(\d+)>',r'(\1+\2/\3)',t)
    t=re.sub(r'<([^<>]*?)/([^<>]*?)>',r'((\1)/(\2))',t)
    t=t.replace('\\surd[','sqrt[').replace('\\surd','sqrt')
    for _ in range(6):
        t=re.sub(r'\\frac\{((?:[^{}]|\{[^{}]*\})*)\}\{((?:[^{}]|\{[^{}]*\})*)\}',r'((\1)/(\2))',t); t=re.sub(r'\\sqrt\{((?:[^{}]|\{[^{}]*\})*)\}',r'sqrt(\1)',t)
    t=t.replace('[','(').replace(']',')').replace('{','(').replace('}',')').replace('^','**')
    t=re.sub(r'\s+','',t)
    k=re.findall(r'sqrt|\*\*|\d+\.\d+|\d+|[A-Za-z]|[-+*/()]',t)
    if ''.join(k)!=t: return None
    o=[]; last=''
    for a in k:
        if last and re.fullmatch(r'\d.*|[A-Za-z]|\)',last) and (re.fullmatch(r'[A-Za-z]|sqrt|\(',a) or (a[0].isdigit() and last==')')): o.append('*')
        o.append('Rational(%s)'%a if a.isdigit() else a); last=a
    return ''.join(o)
ok=bad=skip=0
def val(t,env):
    c=conv(t)
    if c is None or not c: return None
    try: return eval(c,{'sqrt':sqrt,'Rational':Rational},env)
    except NameError: return None
    except Exception as e: return ('ERR',c,str(e))
for pg,mk,L in N:
    env={}
    def setv(s):
        for a in s.split():
            k,v=a.split('=')
            env[{'d':'D'}.get(k,k) if pg in (116,118,120,122,123) else k]=eval(re.sub(r'(?<![\w.])(\d+)',r'Rational(\1)',v),{'Rational':Rational,'sqrt':sqrt,'d':Symbol('D')})
    if pg in (116,118,120,122): env['D']=Symbol('D')
    if (pg,mk) in X: setv(X[pg,mk])
    for l in L:
        if l.startswith('@v'):
            w=l[3:]
            if w=='d=1': env.pop('D',None); continue
            if ',' in w: skip+=1; continue
            setv(w); continue
        if l.startswith('@') or l=='---': continue
        S=[l[2:]] if l.startswith('> ') else re.findall(r'\$([^$]*)\$',l)
        for s in S:
            for q in re.split(r'\\text\{(?:[^{}]|\{[^{}]*\})*\}|\\therefore|\\qquad|\\quad|;|,(?!\d)|::|:',s):
                if '=' not in q or '\\pm' in q or '\\lt' in q: continue
                P=[val(z,env) for z in q.rstrip('. ').split('=')]
                if any(isinstance(z,tuple) for z in P): print('??',pg,mk,q,[z for z in P if isinstance(z,tuple)]); continue
                R=[z for z in P if z is not None]
                if len(R)<2: skip+=1; continue
                if all(simplify(z-R[0])==0 for z in R[1:]): ok+=1
                else: bad+=1; print('NOT EQUAL p.',pg,mk,'|',q.strip(),'|',R)
print('equations that hold',ok,'; not',bad,'; without values',skip)
