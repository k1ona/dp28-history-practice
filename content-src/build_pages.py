# Writes app/index.html (page template + all course content) and content/*.json (read by the Apps Script).
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bands import BANDS
exec(open(os.path.join(HERE, 'ia_content.py')).read())  # IA, SELF
sets = json.load(open(os.path.join(HERE, 'p1_sets.json')))       # built by content_p1.py
sections = json.load(open(os.path.join(HERE, 'sections.json')))  # built by course.py

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
os.makedirs(f'{REPO}/app', exist_ok=True); os.makedirs(f'{REPO}/content', exist_ok=True)
for name, obj in (('sets', sets), ('sections', sections), ('bands', BANDS)):
    open(f'{REPO}/content/{name}.json', 'w').write(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')
data = json.dumps({"sets": sets, "sections": sections, "bands": BANDS, "ia": IA, "self": SELF}, ensure_ascii=False).replace('<', '\\u003c')
page = open(os.path.join(HERE, 'page_template.html')).read().replace('__DATA__', data)
open(f'{REPO}/app/index.html', 'w').write(page)
print('app/index.html', len(page))
