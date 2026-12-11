#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 增量十八轮:6 事件(莫斯科反攻 85 周年/海战无间断潜艇测试二期/米格-29M2+F-4F 预购/AH-64DJP 返场/赫德森 MkV 返售/VBCI T40 预购)。
来源:官方新闻 en_10361/10364/10371/10374/10376/10377 + zh_2920/2919/2928/2933/2932/2934(标题官方原文;正文 EN 与 zh 全文核实,译名取自 zh 官方文)。
背景:第102轮例行更新核对哨兵(12-05 4 篇/12-09 3 篇/12-10 1 篇/12-11 4 篇)——真活动 6,其余为开发日志/预告视频(F-35A/C1 公羊/反舰导弹/潜艇预告/新地图)/暂不收录。
随 wtapi 2.62.0.33 大版本:预购与返售 5 车全部已入库,首次同步挂车。幂等:↻ 按 id 整条替换。"""
import json, io, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

P = 'E:/ah/wtevents-build/site/data/events.json'
d = json.load(io.open(P, encoding='utf-8'))
ev = d['events']
exist = {e['id'] for e in ev}

V = lambda id, zh, en: {'id': id, 'name_zh': zh, 'name_en': en, 'image': '/wtapi/assets/images/%s.png' % id}

n1 = {
 'id': 'memorial_202612', 'type': 'memorial',
 'name_zh': '莫斯科保卫战:苏联反攻 85 周年纪念活动',
 'name_en': '85 Years Since the Soviet Counteroffensive in the Battle of Moscow',
 'bp_season': None,
 'start': '2026-12-04T11:00:00Z', 'end': '2026-12-07T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 4th (11:00 GMT) until December 7th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [],
 'awards': ['「伊万·瓦西里耶维奇·潘菲洛夫」玩家头像(手动领取)'],
 'discounts': [], 'deadlines': [],
 'sub_events': [
   {'name': '纪念任务', 'start': '2026-12-04T11:00:00Z', 'end': '2026-12-07T11:00:00Z',
    'note': '用苏联 III 级及以上载具取得 10,000 任务分;随机战斗均可(守卫模式除外);完成后手动领取(昵称→成就→节假日→莫斯科保卫战)'},
 ],
 'tasks': '苏联 III 级及以上载具任意随机战斗(守卫模式除外)累计 10,000 任务分→潘菲洛夫少将玩家头像;节假日成就分类,完成后需手动领取。',
 'notes': ('1941-12-05 苏军在莫斯科近郊转入反攻,使「巴巴罗萨」计划破产——德军遭二战首个战略性失败。潘菲洛夫少将(第 316 步兵师师长)'
           '1941-11 中旬率部在沃洛科拉姆斯克方向阻击优势敌军,师伤亡惨重,本人于迫击炮袭击中阵亡,追授苏联英雄称号。'
           '库内先例:2021-12 的 80 周年(anniversary_202112,memorial 类)与 2016 版(special_201611_b)均在册。官方文 12-04 11:09 GMT 发布,哨兵 12-05 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10361'], 'zh': ['https://warthunder.com/zh/news/2920']},
}

n2 = {
 'id': 'special_202612_c', 'type': 'special',
 'name_zh': '海战无间断模式开启潜艇测试(第二期)',
 'name_en': 'Submarine Testing in Naval Enduring Confrontation',
 'bp_season': None,
 'start': '2026-12-04T09:00:00Z', 'end': '2026-12-07T09:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 4th (9:00 GMT) until December 7th (9:00 GMT)',
 'dm_event': None,
 'vehicles': [V('us_sub_tang', '刺尾鲷级潜艇', 'Tang-class'), V('germ_sub_type_21', 'XXI 型潜艇', 'Type XXI')],
 'awards': [],
 'discounts': [], 'deadlines': [],
 'sub_events': [
   {'name': '美国阵营:刺尾鲷级潜艇 + 预置舰机', 'start': '2026-12-04T09:00:00Z', 'end': '2026-12-07T09:00:00Z',
    'note': '刺尾鲷级潜艇、弗莱彻号驱逐舰、PBY-5A 卡特琳娜水上飞机'},
   {'name': '德国阵营:XXI 型潜艇 + 预置舰机', 'start': '2026-12-04T09:00:00Z', 'end': '2026-12-07T09:00:00Z',
    'note': 'XXI 型潜艇、Z 43 号驱逐舰、He 111 H-16 轰炸机'},
 ],
 'tasks': ('入口:事件与竞技场 → 无间断对抗:潜艇测试;按海战无间断规则在街机/历史模式进行,两张更新了海床地形的地图(丹麦、莫尔兹比港);'
           '自带 BR 3.7–6.3 的舰机或直接用全员开放的预置舰机(无需拥有);全平台可参加,初步测试无奖励,欢迎反馈报错。'),
 'notes': ('潜艇测试第二期:从第一期的独立事件房改为海战无间断模式内进行(special_202611_g=第一期,11-26→11-30);'
           '两艘测试潜艇同为本库在册活动潜艇(美 us_sub_tang/德 germ_sub_type_21)。官方文 12-04 09:06 GMT 发布,哨兵 12-05 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10364'], 'zh': ['https://warthunder.com/zh/news/2919']},
}

n3 = {
 'id': 'sale_202612_b', 'type': 'sale',
 'name_zh': '米格-29M2 与 F-4F ICE (WTD61) 开放预购',
 'name_en': 'Pre-Orders: MiG-29M2 and F-4F Phantom II KWS LV WTD 61',
 'bp_season': None,
 'start': '2026-12-08T11:02:00Z', 'end': None, 'end_precision': 'none',
 'end_raw': '预购开放至实装(官方未标注截止;历届预购随载具入库的大版本结束)',
 'dm_event': None,
 'vehicles': [V('mig_29m2_egypt', '▄MiG-29M2', 'MiG-29M2'), V('f_4f_kws_lv_wtd61', '◄F-4F KWS LV WTD61', 'F-4F KWS LV WTD 61')],
 'awards': [
   '米格-29M2 包 $79.99:▄MiG-29M2(苏联 VIII 级高级战机)+30 天高级账号+3,000 金鹰;预购限定「天降惩罚」称号+「蒙图」贴花',
   'F-4F KWS LV WTD61 包 $79.99:◄F-4F KWS LV WTD61(德国 VIII 级高级战机)+30 天高级账号+3,000 金鹰;预购限定「鬼怪打击」称号+「准许飞行」贴花',
 ],
 'discounts': [
   {'target': '预购捆绑包 ×2', 'item': 'Pre-order - MiG-29M2 Pack / Pre-order - F-4F KWS LV WTD 61 Pack(各 $79.99)', 'percent': None, 'note': '实装前性能可能调整(官方声明)'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('▄MiG-29M2=米格-35 的出口型(埃及空军):座舱后油箱改为第二名乘员(飞行员-操作员)工位,配出口型「甲虫-M」雷达与先进自卫套件(激光告警+大口径干扰弹);'
           '空战最多 6 枚 RVV-AE(R-77 出口型,主动雷达头)+R-27 系(半主动/红外)+全向 R-73;对地有 T220 瞄准吊舱(热成像)制导激光制导炸弹与 Kh-29 系,'
           '另可挂反辐射/反舰导弹与集束炸弹(后者在「核冲突」模式尤其好用)。◄F-4F KWS LV WTD61=德国空军 F-4F 的 ICE(Improved Combat Efficiency)升级型、'
           'WTD 61(第 61 技术试验所)单位机:AN/APG-65 多模数字雷达可用 AMRAAM(主动雷达头),近距配抗干扰全向红外 AIM-9L/I;F-4F 家族一贯的高速与强加速。'
           '两车均已随 wtapi 2.62.0.33 入库(随 12-10 大版本「Spectre 35」实装)。官方文 12-08 11:02 GMT 发布,哨兵 12-09 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10371'], 'zh': ['https://warthunder.com/zh/news/2928']},
}

n4 = {
 'id': 'sale_202612_c', 'type': 'sale',
 'name_zh': 'YAH-64 中标纪念日:全地形 AH-64DJP 游戏内重新上架',
 'name_en': 'The AH-64DJP (AT) Returns for the Anniversary of the YAH-64 Competition Win',
 'bp_season': None,
 'start': '2026-12-10T11:00:00Z', 'end': '2026-12-14T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'From December 10th (11:00 GMT) until December 14th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [V('ah_64d_lightweight_japan', 'AH-64DJP (AT)', 'AH-64DJP (AT)')],
 'awards': [],
 'discounts': [
   {'target': '高级载具(日本→直升机)', 'item': 'AH-64DJP (AT) 金鹰购 9,270→6,489', 'percent': 30, 'note': '活动结束后恢复原价重新下架'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('纪念 1976-12-10 休斯 YAH-64 在美国「先进攻击直升机」竞标中胜出(对手贝尔 YAH-63;胜出关键是更高的生存性)。AH-64 累计产量 2,700+,'
           '日本亦为其使用国。AH-64DJP (AT) 为日本版阿帕奇的「全地形」构型:滑橇起落架(可在雪地/松软地面起降)、无桅顶雷达,'
           '配 AIM-92「毒刺」空空导弹与远程 AGM-114K「地狱火 II」。车辆已随 wtapi 2.62.0.33 入库。官方文 12-10 11:06 GMT 发布,哨兵 12-11 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10374'], 'zh': ['https://warthunder.com/zh/news/2933']},
}

n5 = {
 'id': 'sale_202612_d', 'type': 'sale',
 'name_zh': '赫德森首飞纪念日:英国版本限时折扣价返售',
 'name_en': 'The Hudson MkV is Available at a Discount to Mark the Anniversary of its First Flight',
 'bp_season': None,
 'start': '2026-12-10T11:00:00Z', 'end': '2026-12-14T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'From December 10th (11:00 GMT) until December 14th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [V('hudson_mk_v', '▄赫德森 Mk V', 'Hudson Mk V')],
 'awards': [],
 'discounts': [
   {'target': '高级载具(英国→空军)', 'item': '▄Hudson Mk V 金鹰购限时 30% 折扣(490 金鹰)', 'percent': 30, 'note': '仅本场促销期间可购(稀有返场)'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('纪念 1938-12-10 洛克希德「赫德森」首飞:次月即向英国交付,二战爆发前数十架入役英国皇家空军;1939 年 10 月初一架赫德森在英国本土起飞的作战中'
           '于日德兰半岛上空击落德机=二战英军本土基地起飞的首个空战战果;敦刻尔克掩护与皇家澳大利亚空军太平洋战场亦有大量使用。'
           'Mk V 装 2×普惠 R-1830-S3C4-G(各 1,200 马力),5 挺勃朗宁机枪+100/250 磅炸弹+穿甲火箭,空战/对地/反舰多面手。'
           '车辆已随 wtapi 2.62.0.33 入库。官方文 12-10 09:12 GMT 发布,哨兵 12-11 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10376'], 'zh': ['https://warthunder.com/zh/news/2932']},
}

n6 = {
 'id': 'sale_202612_e', 'type': 'sale',
 'name_zh': 'VBCI (T40) 开放预购',
 'name_en': 'Pre-Order: VBCI/T40',
 'bp_season': None,
 'start': '2026-12-10T12:04:00Z', 'end': None, 'end_precision': 'none',
 'end_raw': '预购开放至实装(官方未标注截止;历届预购随载具入库的大版本结束)',
 'dm_event': None,
 'vehicles': [V('fr_vbci_philoctetes', 'VBCI/T40', 'VBCI/T40')],
 'awards': [
   '预购包 $69.99:VBCI/T40(法国 VII 级高级步兵战车)+20 天高级账号+2,500 金鹰;预购限定「叛逆者」称号+「高卢战士」贴花',
 ],
 'discounts': [
   {'target': '预购捆绑包', 'item': 'Pre-order - VBCI/T40 Pack($69.99)', 'percent': None, 'note': '实装前性能可能调整(官方声明)'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('VBCI Mk.II 8×8 轮式步战升级原型的 T40 炮塔版:40 mm CTA(埋头弹)机关炮(APFSDS/榴霰/可编程空爆高爆弹),炮塔两侧各一具「阿克隆 MP」'
           '发射后不管反坦克导弹(串联战斗部,亦可反直升机),火控含激光测距/全乘员热成像/自动目标跟踪;底盘极速 100 km/h——快速二线支援与占点车。'
           '车辆已随 wtapi 2.62.0.33 入库。官方文 12-10 12:04 GMT 发布,哨兵 12-11 04:53 报新。'),
 'sources': {'en': ['https://warthunder.com/en/news/10377'], 'zh': ['https://warthunder.com/zh/news/2934']},
}

for n in (n1, n2, n3, n4, n5, n6):
    if n['id'] in exist:
        ev[ev.index(next(e for e in ev if e['id'] == n['id']))] = n; print('↻', n['id'])
    else:
        ev.append(n); print('+', n['id'])

d['generated_at'] = '2026-12-11T14:10:00Z'
d['build'] = 'inc18-20261211'
d['counts'] = {'events': len(ev), 'by_type': dict(Counter(e.get('type') for e in ev)),
               'with_discounts': sum(1 for e in ev if e.get('discounts'))}
json.dump(d, io.open(P, 'w', encoding='utf-8', newline=''), ensure_ascii=False, indent=1)
print('events:', len(ev), '| by_type:', d['counts']['by_type'])
print('SAVED')
