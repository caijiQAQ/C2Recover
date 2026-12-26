"""Add effect IDs and parameter names from a trusted local C2 SDK installation."""
import json,sys,xml.etree.ElementTree as ET
from pathlib import Path
catalog=Path(__file__).resolve().parents[1]/'src/catalog.json'
data=json.loads(catalog.read_text('utf-8'))
data['effects']={}
for path in sorted(Path(sys.argv[1]).glob('*.xml')):
    root=ET.parse(path).getroot()
    if root.tag!='c2effect': continue
    data['effects'][root.findtext('id')]={
        'name': root.findtext('name'), 'author': root.findtext('author',''),
        'params': [p.findtext('name') for p in root.findall('parameters/param')]}
print('effects',len(data['effects']))
catalog.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')), encoding='utf-8')
