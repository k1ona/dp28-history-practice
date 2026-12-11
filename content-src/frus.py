# Helper: search and print FRUS TEI documents (notes stripped, tails kept)
import sys, re, xml.etree.ElementTree as ET
NS={'t':'http://www.tei-c.org/ns/1.0'}
T='{http://www.tei-c.org/ns/1.0}'
def text_of(el, keep_notes=False):
    out=[]
    def walk(e):
        tag=e.tag.replace(T,'')
        if tag=='note' and not keep_notes:
            if e.tail: out.append(e.tail); 
            return
        if tag in ('p','head','dateline','closer','signed','item','row','list','table','opener','salute'): out.append('\n')
        if e.text: out.append(e.text)
        for c in e: walk(c)
        if e.tail: out.append(e.tail)
    walk(el)
    return re.sub(r'[ \t]+',' ',''.join(out)).strip()
def docs(path):
    root=ET.parse(path).getroot()
    for d in root.iter(T+'div'):
        if d.get('type')=='document': yield d
cmd,path=sys.argv[1],sys.argv[2]
if cmd=='search':
    kws=[k.lower() for k in sys.argv[3:]]
    for d in docs(path):
        txt=text_of(d).lower()
        n=sum(txt.count(k) for k in kws)
        if n>=2:
            h=d.find('t:head',NS); 
            print(d.get('n'), n, text_of(h)[:150].replace('\n',' ') if h is not None else '')
elif cmd=='show':
    for d in docs(path):
        if d.get('n')==sys.argv[3]:
            print(text_of(d, keep_notes=len(sys.argv)>4))
if cmd=='paras':
    # paras <vol> <kw> [docnums...] : print paragraphs containing keyword
    kw=sys.argv[3].lower(); only=set(sys.argv[4:])
    for d in docs(path):
        if only and d.get('n') not in only: continue
        h=d.find('t:head',NS)
        hits=[text_of(p) for p in d.iter(T+'p') if kw in text_of(p).lower()]
        if hits:
            dl=d.find('.//t:dateline',NS)
            print('#### doc',d.get('n'),'|',text_of(h)[:120].replace('\n',' '),'|',(text_of(dl) if dl is not None else '')[:80].replace('\n',' '))
            for x in hits: print('  >',x[:1500].replace('\n',' '))
