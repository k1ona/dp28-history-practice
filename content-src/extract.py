import os as _os
HERE = globals().get('HERE') or _os.path.dirname(_os.path.abspath(__file__))
# Builds verbatim extracts from FRUS TEI: spans (start, end) joined with " … "
import sys, re, json
sys.argv=['x','show','x']  # prevent frus.py CLI from running
import importlib.util
spec=importlib.util.spec_from_file_location('frus',HERE + '/frus.py')
src=open(HERE + '/frus.py').read().split("cmd,path=sys.argv[1],sys.argv[2]")[0]
ns={}; exec(src,ns)
def doctext(vol,n):
    for d in ns['docs'](f'/tmp/frus/{vol}.xml'):
        if d.get('n')==str(n):
            t=ns['text_of'](d)
            return re.sub(r'\s+',' ',t)
    raise KeyError(n)
def extract(vol,n,spans):
    t=doctext(vol,n); parts=[]
    for a,b in spans:
        i=t.find(a)
        if i<0: raise ValueError(f'start not found {vol} {n}: {a}')
        j=t.find(b,i)
        if j<0: raise ValueError(f'end not found {vol} {n}: {b}')
        parts.append(t[i:j+len(b)].strip())
    return parts
