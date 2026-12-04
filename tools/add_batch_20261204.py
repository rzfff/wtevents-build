#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 增量十七轮:2 事件(幻影 2000-9EAD 预购 / WTCS 第七赛季电竞涂装物资箱)。
来源:官方新闻 en_10353/10355/10356 + zh_2910/2911/2914(标题官方原文;正文 EN 与 zh 全文核实,译名取自 zh 官方文)。
背景:哨兵 2026-12-03/12-04 04:53 各报新 2/3 篇——真活动 2 篇(预购按护栏属促销;物资箱与 market_202609=Trophy VI 同型),
其余为开发日志(10354 龙息战车 devblog=已录活动的载具介绍/10357 弹重选择/12-02 两篇)与电竞战队礼包文(10353,
按 market_202609 先例不单独立卡、折扣并入本批 market 卡)。幂等:↻ 按 id 整条替换。"""
import json, io, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

P = 'E:/ah/wtevents-build/site/data/events.json'
d = json.load(io.open(P, encoding='utf-8'))
ev = d['events']
exist = {e['id'] for e in ev}

n1 = {
 'id': 'sale_202612', 'type': 'sale',
 'name_zh': '幻影 2000-9EAD 开放预购',
 'name_en': 'Pre-Order: Mirage 2000-9EAD',
 'bp_season': None,
 'start': '2026-12-03T11:08:00Z', 'end': None, 'end_precision': 'none',
 'end_raw': '预购开放至实装(官方未标注截止;历届预购随载具入库的大版本结束)',
 'dm_event': None,
 'vehicles': [],
 'awards': [
   '预购包 $79.99:Mirage 2000-9EAD(法国 VIII 级高级战机)+30 天高级账号+3,000 金鹰',
   '预购限定:「沙漠之翼」(Wings of the Desert)称号 + 「沙漠猎鹰」(Desert Falcon)贴花',
 ],
 'discounts': [
   {'target': '预购捆绑包', 'item': 'Pre-order - Mirage 2000-9EAD($79.99,含称号/贴花为预购限定)', 'percent': None, 'note': '实装前性能可能调整(官方声明)'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('Mirage 2000-9EAD=阿拉伯联合酋长国空军操作的多用途战机,游戏内为幻影家族最现代化改型:三角翼高速高机动;'
           '空战挂 MICA-EM(主动雷达头,超视距)+ R550 Magic 2(全向红外,游戏内最佳短程弹之一);对地有「狙击手」(Sniper)瞄准吊舱与'
           '最多 4 枚 PGM 500/3 精确制导炸弹(人在回路 MITL);配先进雷达/雷达告警器/自动投放干扰的自卫套件。'
           '载具暂未随 wtapi 2.61.0.64 入库(该版零新载具)——历届预购车通常随下个大版本入库,入库后补挂(同 fa_18d_late/q_5d 先例)。'
           '官方文 12-03 11:08 GMT 发布,哨兵 12-04 04:53 报新;2026-12-04 增量十七轮收录(预购属促销护栏)。'),
 'sources': {'en': ['https://warthunder.com/en/news/10355'], 'zh': ['https://warthunder.com/zh/news/2911']},
}

n2 = {
 'id': 'market_202612', 'type': 'market',
 'name_zh': '40 款全新涂装随 WTCS 第七赛季电竞涂装物资箱加入游戏',
 'name_en': '40 New Camouflages Now Available in the WTCS Trophy VII!',
 'bp_season': None,
 'start': '2026-12-03T15:09:00Z', 'end': None, 'end_precision': 'none',
 'end_raw': '物资箱长期在役(随下一期替换),无固定截止',
 'dm_event': None,
 'vehicles': [],
 'awards': [
   '40 款涂装优惠券(18 空军+22 地面,含 NF-5A「奥兰治」/F-14D (VF-11)「食人鱼」/F-15EX「铁鹰」/F/A-18D「冲锋者」/J-16/Su-30MKK/ALPHA 喷气攻击机「无畏」/F-2A ADTW「忠胜」/MiG-25PD「宇宙」/ARIETE「韦尔特里」/「公羊」PSO「谜」/豹 2A8「城市战士」/虎王「世界痛苦」等,作者来自 WT.Live)',
   'WTCS Trophy VII Box + Esports 钥匙(Market 以 GJN 购买,收入与涂装作者分成)',
   '稀有载具优惠券',
 ],
 'discounts': [
   {'target': '捆绑包', 'item': 'The WTCS 2026 Season Bundle(8 款战队礼包合计)31.92→25.54', 'percent': 20, 'note': None},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': '打普通随机战斗概率获得物资箱(今后参加电竞活动/锦标赛掉率提高);PS/Xbox 玩家可在道具商店以金鹰购买;开箱需 Market 购 Esports 钥匙(GJN);涂装券可自用激活或在 Market 挂售换 GJN(与作者分成),箱与钥匙本身也可交易。',
 'notes': ('WTCS 电竞物资箱第 VII 期(库内第 II~VI 期均有收录;market_202609=Trophy VI 同型)。'
           '同期上架 2026 赛季八强战队礼包 8 款(DODEC/AVReS/Voyager/LEET/FiveSticks/Invictus/MRCLS/Jinx,各 $3.99:'
           'M1A2 SEPv2/SEPv3、T-90M (Arena-M)、Su-30SM2、Su-30MKK、VT4A1、WZ1001(E) LCT、勒克莱尔 S1、J-16 等涂装+队徽个人资料背景+300 金鹰),'
           '12-02 起售至 2027-10-02,主机端 12-03 起——按 market_202609 先例不单独立卡,折并本卡(战队礼包文 en10353/zh2910 挂第二来源)。'
           '官方文 12-03 15:09 GMT 发布,哨兵 12-04 04:53 报新;2026-12-04 增量十七轮收录。'),
 'sources': {'en': ['https://warthunder.com/en/news/10356', 'https://warthunder.com/en/news/10353'],
             'zh': ['https://warthunder.com/zh/news/2914', 'https://warthunder.com/zh/news/2910']},
}

for n in (n1, n2):
    if n['id'] in exist:
        ev[ev.index(next(e for e in ev if e['id'] == n['id']))] = n; print('↻', n['id'])
    else:
        ev.append(n); print('+', n['id'])

d['generated_at'] = '2026-12-04T09:30:00Z'
d['build'] = 'inc17-20261204'
d['counts'] = {'events': len(ev), 'by_type': dict(Counter(e.get('type') for e in ev)),
               'with_discounts': sum(1 for e in ev if e.get('discounts'))}
json.dump(d, io.open(P, 'w', encoding='utf-8', newline=''), ensure_ascii=False, indent=1)
print('events:', len(ev), '| by_type:', d['counts']['by_type'])
print('SAVED')
