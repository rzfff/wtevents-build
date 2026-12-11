# -*- coding: utf-8 -*-
"""2026-12-11 第102轮补挂:sale_202612(幻影 2000-9EAD 预购)——预购车已随 2.62.0.33 入库,按上轮备注补挂。幂等。"""
import json, io, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

P = 'E:/ah/wtevents-build/site/data/events.json'
d = json.load(io.open(P, encoding='utf-8'))
ev = d['events']
e = next(x for x in ev if x['id'] == 'sale_202612')
assert e['vehicles'] == [], e['vehicles']
e['vehicles'] = [{'id': 'mirage_2000_9ead_uae', 'name_zh': '▄Mirage 2000-9EAD', 'name_en': 'Mirage 2000-9EAD',
                  'image': '/wtapi/assets/images/mirage_2000_9ead_uae.png'}]
e['notes'] = e['notes'].replace(
    '载具暂未随 wtapi 2.61.0.64 入库(该版零新载具)——历届预购车通常随下个大版本入库,入库后补挂(同 fa_18d_late/q_5d 先例)。',
    '载具已随 wtapi 2.62.0.33 大版本(Spectre 35)入库(mirage_2000_9ead_uae,2026-12-11 第102轮补挂)。')
assert '已随 wtapi 2.62.0.33' in e['notes']
d['generated_at'] = '2026-12-11T14:40:00Z'
d['build'] = 'inc18-20261211'
json.dump(d, io.open(P, 'w', encoding='utf-8', newline=''), ensure_ascii=False, indent=1)
print('sale_202612 补挂 mirage_2000_9ead_uae;events:', len(ev))
