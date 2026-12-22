"""check_numbers.py : the number words of every paragraph, Latin against English as multisets. The lines that it prints are differences of wording only
(decem et novem, nineteen; quadruplum, four times; a hundred and thirty-two after a two) and words supplied in the English."""
import re,difflib; from pathlib import Path; from collections import Counter
L=[l.split('\t',1) for l in (Path(__file__).parent/'latin.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')]
E=[l.split('\t',1) for l in (Path(__file__).parent/'english.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')]
LA=[(r'du(o|e|os|as|orum|arum|obus|abus)','2'),(r'tr(es|ia|ium|ibus)','3'),(r'quattuor','4'),(r'quinque','5'),(r'sex','6'),(r'septem','7'),(r'octo','8'),(r'novem','9'),(r'decem','10'),(r'undecim','11'),(r'duodecim','12'),(r'tredecim','13'),(r'quattuordecim','14'),(r'quindecim','15'),(r'sedecim','16'),
 (r'viginti','20'),(r'triginta','30'),(r'quadraginta','40'),(r'quinquaginta','50'),(r'sexaginta','60'),(r'septuaginta','70'),(r'octo?ginta|octuaginta|octuagies','80'),(r'nonaginta','90'),(r'centum|centesime','100'),(r'ducent\w+','200'),(r'trecent\w+','300'),(r'quadringent\w+','400'),(r'quingent\w+','500'),(r'sexcent\w+','600'),(r'mille','1000'),
 (r'semis|medieta\w+|media','1/2'),(r'terti(a|e|am|as|is|arum)','1/3'),(r'quart(a|e|am|as|is|arum)|quadragesim\w+ quart\w+','1/4'),(r'quint(a|e|am|as|is|arum)','1/5'),(r'sext(a|e|am|as|is)','1/6'),(r'septim(a|e|am)','1/7'),(r'non(e|as|is)','1/9')]
EN=[(r'two|twice','2'),(r'three','3'),(r'four','4'),(r'five','5'),(r'six','6'),(r'seven','7'),(r'eight','8'),(r'nine','9'),(r'ten','10'),(r'eleven','11'),(r'twelve','12'),(r'thirteen','13'),(r'fourteen','14'),(r'fifteen','15'),(r'sixteen','16'),(r'nineteen','19'),(r'twenty','20'),(r'thirty','30'),(r'forty','40'),(r'fifty','50'),(r'sixty','60'),(r'seventy','70'),(r'eighty','80'),(r'ninety','90'),(r'hundred','100'),(r'thousand','1000'),
 (r'half|halve|halving|halved|halves','1/2'),(r'thirds?','1/3'),(r'quarters?|fourths?','1/4'),(r'fifths?','1/5'),(r'sixths?','1/6'),(r'sevenths?','1/7'),(r'ninths?','1/9')]
def tok(t,M):
    O=[]
    for w in re.findall(r'[a-z]+',t.lower()):
        for r,v in M:
            if re.fullmatch(r,w): O.append(v); break
    return O
for a,b in zip(L,E):
    if a[0]=='F': continue
    x=tok(re.sub(r'\[p \d+\]','',a[1]),LA); y=tok(re.sub(r'\{\{.*?\}\}|\[p \d+\]','',b[1]),EN); z=[]
    i=0
    while i<len(y):
        if i+1<len(y) and y[i+1]=='100' and y[i] in '23456': z.append(str(int(y[i])*100)); i+=2; continue
        z.append(y[i]); i+=1
    cx,cz=Counter(x),Counter(z); d1=cx-cz; d2=cz-cx
    if d1 or d2: print(a[0],'only Latin',dict(d1),'only English',dict(d2))
