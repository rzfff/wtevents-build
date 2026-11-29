#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11-29 增量十五轮:1 事件(黑色星期五专题折扣)。
来源:官方新闻 en_10345 + zh_2902(标题官方原文;正文 EN 与 zh 全文核实,译名取自 zh 官方文)。
背景:哨兵 2026-11-28 04:53 与两篇开发日志同批报新(10346 VN20 / 10347 社区更新 14 期属 development 类按先例不收);
本篇是年度黑色星期五促销,库内 2016–2025 每年都有收录(去年 sale_202511_b,组合完全相同)。幂等:↻ 按 id 整条替换。"""
import json, io, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

P = 'E:/ah/wtevents-build/site/data/events.json'
d = json.load(io.open(P, encoding='utf-8'))
ev = d['events']
exist = {e['id'] for e in ev}

V = lambda id, zh, en: ({'id': id, 'name_zh': zh, 'name_en': en, 'image': f'/wtapi/assets/images/{id}.png'} if zh
                        else {'id': id, 'name_en': en, 'image': f'/wtapi/assets/images/{id}.png'})

n1 = {
 'id': 'sale_202611_f', 'type': 'sale',
 'name_zh': '黑色星期五专题折扣开启!',
 'name_en': 'It’s Time for Black Friday in War Thunder!',
 'bp_season': None,
 'start': '2026-11-27T11:00:00Z', 'end': '2026-12-04T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'From November 27th 11:00 GMT until December 4th 11:00 GMT',
 'dm_event': None,
 'vehicles': [
   V('ka_50', '卡-50 黑鲨', 'Ka-50 Black Shark'),
   V('us_m18_hellcat_black_cat', 'M18“黑猫”', 'M18 “Black Cat”'),
   V('uk_a_43_black_prince', 'A43 黑亲王', 'A43 Black Prince'),
   V('p-61a_1', 'P-61A-11 黑寡妇', 'P-61A-1 Black Widow'),
 ],
 'awards': [
   '专属头衔「隐入黑暗」(Back in Black):①「黑色星期五」捆绑包自带;②已拥有包内全部 4 款载具的玩家(全平台)在 12 月 4 日截止前完成战斗场次同样可得'
   '(中文文:使用每款载具各完成 3 场;英文文:用任一载具打 3 场——两版表述不一,以游戏内任务说明为准)',
 ],
 'discounts': [
   {'target': '捆绑包', 'item': '「黑色星期五」捆绑包(卡-50 黑鲨礼包 / M18“黑猫”礼包 / A43 黑亲王礼包 / P-61A-11 黑寡妇礼包 + 专属头衔「隐入黑暗」):133→66.48 美元,国区 956→478 元',
    'percent': 50, 'note': '最终价取决于已拥有包内多少内容,需登录商店查看专属价格'},
   {'target': '礼包', 'item': '包内 4 个礼包单购:卡-50 黑鲨 / M18“黑猫” / A43 黑亲王 / P-61A-11 黑寡妇(七折)', 'percent': 30, 'note': '与捆绑包同期'},
 ],
 'deadlines': [{'what': '已拥有全部 4 款载具的玩家领取「隐入黑暗」头衔的任务截止', 'when': '2026-12-04T11:00:00Z'}],
 'sub_events': [],
 'tasks': 'Gaijin 商店购「黑色星期五」捆绑包(−50%)或单买包内礼包(−30%);已拥有全部 4 款载具者按官方说明完成战斗场次即可得「隐入黑暗」头衔。',
 'notes': ('年度黑色星期五促销(库内 2016–2025 每年都有收录;去年 sale_202511_b 是同样的四包+头衔组合)。折扣仅限 PC/Mac/Linux,'
           'PlayStation 与 Xbox 用户在各自平台商店购买同规格礼包。四台车均为高级载具:卡-50(VII 级 BR 11.7)/M18“黑猫”(III 级 BR 6.0)/'
           'A43 黑亲王(III 级 BR 6.0)/P-61A-1 黑寡妇(II 级 BR 3.7,游戏内名即写作 P-61A-11)。'
           '官方文 11-27 发布,哨兵 11-28 04:53 报新;2026-11-29 增量十五轮补录。'),
 'sources': {'en': ['https://warthunder.com/en/news/10345'], 'zh': ['https://warthunder.com/zh/news/2902']},
}

for n in (n1,):
    if n['id'] in exist:
        ev[ev.index(next(e for e in ev if e['id'] == n['id']))] = n; print('↻', n['id'])
    else:
        ev.append(n); print('+', n['id'])

d['generated_at'] = '2026-11-29T10:00:00Z'
d['build'] = 'inc15-20261129'
d['counts'] = {'events': len(ev), 'by_type': dict(Counter(e.get('type') for e in ev)),
               'with_discounts': sum(1 for e in ev if e.get('discounts'))}
json.dump(d, io.open(P, 'w', encoding='utf-8', newline=''), ensure_ascii=False, indent=1)
print('events:', len(ev), '| by_type:', d['counts']['by_type'])
print('SAVED')
