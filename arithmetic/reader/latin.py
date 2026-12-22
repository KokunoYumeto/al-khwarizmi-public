"""The Latin text as paragraphs and sentences, from arithmetic/anchors.tsv of the repository (one row per printed line)."""
import csv,re,os
K=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')+'/../..'
def rows():
    return [r for r in csv.DictReader(open(K+'/arithmetic/anchors.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE) if 7<=int(r['frame'])<=29]
def paragraphs():
    """[{first, last, text}] ; text joined over the line ends, with {p:N} and {f:N} at the places of pages and leaves, {l:anchor} dropped"""
    P=[]; page=None; fol=None
    for r in rows():
        k=r['kind']; t=r['text']
        if k in('footnote','note') or '-N' in r['anchor']: continue
        if k in('centre','heading') : 
            if r['margin']: fol=r['margin']
            continue
        if r['margin']: fol=r['margin']
        new=(k=='paragraph' or k=='indent' or not P)
        mark=''
        if r['printed_page']!=page: page=r['printed_page']; mark='{p:%s}'%page
        if fol:
            m=re.search(r'(\d+)\D+(recto|verso)',re.sub(r'[{}]|i:','',fol)); f='{f:%s%s}'%(m.group(1),m.group(2)[0]); fol=None
            if '|' in t: t=t.replace('|',f,1)
            else: mark+=f
        if new: P.append(dict(first=r['anchor'],text=mark+t))
        else:
            q=P[-1]; 
            if q['text'].endswith('-'): q['text']=q['text'][:-1]+mark+t if not mark else q['text'][:-1]+mark+t
            else: q['text']+=' '+mark+t
        P[-1]['last']=r['anchor']
    return P
def plain(t):
    t=re.sub(r'\{(?:p|f):[^{}]*\}','',t); t=re.sub(r'\{sup:([^{}]*)\}','',t); t=re.sub(r'\{(?:sc|i|b):([^{}]*)\}',r'\1',t); return t
SPLIT=re.compile(r'(?:(?<=[.])|(?<=[.]\{sup:or\}))\s*(?=(?:\{[pf]:[^{}]*\})*\|?\s*[A-Z])')
def sentences(t):
    out=[]; 
    for s in SPLIT.split(t):
        if out and re.fullmatch(r'.*(Dixit algoritmi:)?',s) and not s.strip(): continue
        out.append(s)
    return [s for s in out if s.strip()]
