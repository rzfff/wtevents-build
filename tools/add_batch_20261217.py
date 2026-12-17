#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 增量十九轮:6 事件(十二月月度贴花/歼轰-7A 原型机首飞纪念回归/GBT-155 重新上架折扣/时线:新年大片动机载具活动/游戏内冬季特惠/雪人银狮物资箱)。
背景:第104轮例行更新核对哨兵(12-12~12-17 报 11 篇)——真活动 6,其余为开发日志与版本发布文(J-35 蓝鲨/相机与界面/战损贴花/幽灵 3.5 版本发布/公平游戏 12 月,均不收录)。
口径:时线:新年大片活动的 4 台奖励载具已随 wtapi 2.63.0.15 入库并带 winter_2027 活动标签,即挂;雪人按先例(special_202412_c 雪景球)不挂车(箱内为往届冬活载具,清单写进 awards)。
幂等 ↻:重复跑覆盖同 id。"""
import json, io, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

P = 'E:/ah/wtevents-build/site/data/events.json'
d = json.load(io.open(P, encoding='utf-8'))
ev = d['events']
exist = {e['id'] for e in ev}

V = lambda id, zh, en: {'id': id, 'name_zh': zh, 'name_en': en, 'image': '/wtapi/assets/images/%s.png' % id}

n1 = {
 'id': 'festive_202612', 'type': 'festive',
 'name_zh': '十二月月度历史贴花',
 'name_en': 'Monthly Decals for December',
 'bp_season': None,
 'start': '2026-12-14T11:00:00Z', 'end': '2027-01-14T09:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 14th (11:00 GMT) until January 14th (09:00 GMT)',
 'dm_event': None,
 'vehicles': [],
 'awards': ['十二月历史贴花 5 枚(含英国「圣诞快乐」标语[飓风 P5170 机尾临时涂装]、德国 U-93 潜艇早期徽章、意大利金色半人马团徽、以色列装甲师徽记等;文章另含圣诞主题小故事)'],
 'discounts': [], 'deadlines': [], 'sub_events': [],
 'tasks': 'III 级及以上载具完成对应任务逐枚获取(如英国飞机打 20 场且战斗活跃度 ≥60%、德国载具 5 次进入前 5 名等);机库内点「追踪进度」可盯进度',
 'notes': ('月度历史贴花系列 2026 年最后一期;官方在文中预告「潜艇即将随后续更新加入」(12-17 已随 2.63 实装)。'
           '先例:festive_202611(11-12→12-11)。文章上线 12-14 11:00 GMT,哨兵 12-17 检出。'),
 'sources': {'en': ['https://warthunder.com/en/news/10385'], 'zh': ['https://warthunder.com/zh/news/2941']},
}

n2 = {
 'id': 'sale_202612_f', 'type': 'sale',
 'name_zh': '歼轰-7 首飞纪念日:歼轰-7A 原型机限时回归',
 'name_en': 'JH-7A Prototype Returns at a Discount for the JH-7\u2019s First Flight Anniversary',
 'bp_season': None,
 'start': '2026-12-14T11:00:00Z', 'end': '2026-12-17T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 14th (11:00 GMT) until December 17th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [V('jh_7a_prototype', '歼轰-7A 原型机', 'JH-7A Prototype')],
 'awards': [],
 'discounts': [
   {'target': '高级载具(中国·空军)', 'item': '歼轰-7A 原型机 金鹰价 30% 折扣(9,800→6,860 金鹰)', 'percent': 30, 'note': '促销结束后回归原价再售'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('歼轰-7「飞豹」1988-12-14 首飞;原型机为双座超音速歼击轰炸机,可挂 C-802 空舰导弹与激光制导炸弹。'
           '随 wtapi 2.62.0.35 起在库。文章上线 12-14 11:00 GMT,哨兵 12-17 检出。'),
 'sources': {'en': ['https://warthunder.com/en/news/10386'], 'zh': ['https://warthunder.com/zh/news/2942']},
}

n3 = {
 'id': 'sale_202612_g', 'type': 'sale',
 'name_zh': 'GBT 155 重新上架,限时折扣开启',
 'name_en': 'The Vickers GBT 155 is Available at a Discount for Golden Eagles',
 'bp_season': None,
 'start': '2026-12-15T11:00:00Z', 'end': '2026-12-17T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 15th (11:00 GMT) until December 17th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [V('uk_vickers_gbt_155', 'GBT 155', 'Vickers GBT 155')],
 'awards': [],
 'discounts': [
   {'target': '高级载具(英国·陆军)', 'item': 'GBT 155 金鹰价 30% 折扣(4,880→3,416 金鹰)', 'percent': 30, 'note': '限量折扣窗,结束恢复原价'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('维克斯 GBT 155:AS90「勇敢的心」155mm 自行火炮的轮式出口方案;纪念 1998-12-15 英国国防部立项对 AS90 系统的进一步升级。'
           '2.62 大版本实装车,随 wtapi 2.62.0.35 起在库。文章上线 12-15 11:00 GMT,哨兵 12-17 检出。'),
 'sources': {'en': ['https://warthunder.com/en/news/10388'], 'zh': ['https://warthunder.com/zh/news/2945']},
}

n4 = {
 'id': 'marathon_202612', 'type': 'marathon',
 'name_zh': '时线:新年大片!刺激开机,动机载具活动开幕',
 'name_en': 'The New Year\u2019s Action Movie Event',
 'bp_season': None,
 'start': '2026-12-18T11:00:00Z', 'end': '2027-01-07T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 18th (11:00 GMT) until January 7th (11:00 GMT)',
 'dm_event': 'winter_2027',
 'vehicles': [V('su_22m4_iriaf', '▄苏-22M4', 'Su-22M4 (Iran)'),
              V('r_38_belgium', '▄R-38', 'R-38 (Belgium)'),
              V('uk_battleship_king_georg_v', '英王乔治五世', 'HMS King George V'),
              V('us_himag', 'HIMAG', 'HIMAG')],
 'awards': ['玩家头像框、装饰物与贴花(随任务逐步解锁)', '8 枚「功勋标记」可兑一台载具的不可交易券'],
 'discounts': [],
 'deadlines': [
   {'what': '漏掉的「功勋标记」补购', 'when': '2027-01-12T11:00:00Z', 'note': '成就窗口内用金鹰补购'},
   {'what': '载具券开市交易', 'when': '2027-01-12T11:00:00Z', 'note': '市场可交易券自此可上架'},
   {'what': '「券升级」道具失效', 'when': '2027-02-01T12:00:00Z'},
 ],
 'sub_events': [
   {'name': '任务制奖励载具', 'start': '2026-12-18T11:00:00Z', 'end': '2027-01-07T11:00:00Z',
    'note': '苏联 VII 级活动机 ▄苏-22M4(伊朗版,带 Oghab-11 瞄准吊舱与 Yasin 滑翔弹等新弹药)/法国 II 级高级机 ▄R-38(比利时,雷纳尔公司 30 年代末原型机,社区作者 NovA29 制作)/英国 VI 级活动舰 英王乔治五世号(1945 年配置,10 门 356mm 主炮)/美国 VII 级活动车 HIMAG(履带车里最快的 115 km/h)'},
 ],
 'tasks': ('随机战斗 III 级及以上(或用活动车自 I 级)攒任务分,每 40,000 分得一枚「功勋标记」;每两天 11:00 GMT 刷新一枚同名任务;'
           '每类 8 枚标记=一台载具的券;漏掉的标记 2027-01-12 前可在成就窗口用金鹰补购。分值随等级与模式有乘数。'),
 'notes': ('2027 新年档期活动,-datamine 活动标签 winter_2027,4 台奖励车全部已随 wtapi 2.63.0.15 入库(其中英王乔治五世/HIMAG 原为 2.62 实装车,'
           '本届转为活动奖励渠道)。文章上线 12-17,哨兵当日检出;活动 12-18 开幕。'),
 'sources': {'en': ['https://warthunder.com/en/news/10395'], 'zh': ['https://warthunder.com/zh/news/2951']},
}

n5 = {
 'id': 'sale_202612_h', 'type': 'sale',
 'name_zh': '《战争雷霆》游戏内冬季特惠',
 'name_en': 'The In-Game Winter Sale in War Thunder',
 'bp_season': None,
 'start': '2026-12-17T11:00:00Z', 'end': '2026-12-23T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 17th (11:00 GMT) until December 23rd (11:00 GMT)',
 'dm_event': None,
 'vehicles': [],
 'awards': [],
 'discounts': [
   {'target': '全部载具(银狮/金鹰购)', 'item': '一律 50% 折扣', 'percent': 50,
    'note': '例外:「幽灵 3.5」「鹰之暗影」「天空奥德赛」三个大版本实装的载具及其改装/尾翼/备份不打折;全部中队载具不打折'},
   {'target': '改装件/尾翼/备份载具', 'item': '一律 50% 折扣', 'percent': 50},
   {'target': '高级账户(90/365 天)', 'item': '50% 折扣(游戏内与 Gaijin 商店)', 'percent': 50},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('每年 12 月的游戏内冬季促销(先例:sale_202512_c[2025-12-18→12-24]/sale_202212_b/sale_201812/sale_201712);'
           '12-23 另发一篇补充公告(预告过)。文章上线 12-17 11:00 GMT,哨兵当日检出。'),
 'sources': {'en': ['https://warthunder.com/en/news/10396'], 'zh': ['https://warthunder.com/zh/news/2952']},
}

n6 = {
 'id': 'special_202612_d', 'type': 'special',
 'name_zh': '雪人银狮物资箱上架',
 'name_en': 'The Snowman for Silver Lions',
 'bp_season': None,
 'start': '2026-12-17T11:00:00Z', 'end': '2027-01-13T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'December 17th (11:00 GMT) until January 13th (11:00 GMT)',
 'dm_event': None,
 'vehicles': [],
 'awards': [
   '往届冬季活动载具(部分首度以券形式放出、可在市场交易):H-75M、CRV Block 2、米格-25PD、IJN 土佐、LVT-4/40、PT-658、'
   '英俊战士 Mk I (40mm)、PT-76-57、LCM(6) Zippo、丘吉尔鳄鱼、A-1H、HMS Gay Archer、布雷达 90/53、'
   '攻击者 Mk.88、摩尔曼斯克、He 177 A-3、RN 路易吉·卡多纳、Re.2005 (VDM)、T-80UD/BE、幼狮 C.10、IJN 桐生、'
   'M.B.151C.1、幻影 2000C-S4、Vilkas、密西西比号、J9 Early、M8A1 GMC、I-301 等(部分仅直充入账)',
   '装饰物/贴花/头像(雪人/新年招牌/烟花棒/圣诞矮人/滑雪者等)+消耗品(油料/备份/赌注指令/随机涂装/1 天高级)',
 ],
 'discounts': [
   {'target': '银狮物资箱', 'item': '雪人 60,000 银狮/个', 'percent': None, 'note': '开箱随机;往届冬活载具池'},
 ],
 'deadlines': [], 'sub_events': [],
 'tasks': None,
 'notes': ('每年 12 月的银狮雪人箱(先例:special_202412_c 雪景球、special_202508 爆炸西瓜);'
           '文章上线 12-17 11:00 GMT,哨兵当日检出。箱内载具均为往届冬活车,不重复挂车(与雪景球先例一致)。'),
 'sources': {'en': ['https://warthunder.com/en/news/10397'], 'zh': ['https://warthunder.com/zh/news/2953']},
}

for n in (n1, n2, n3, n4, n5, n6):
    if n['id'] in exist:
        ev[ev.index(next(e for e in ev if e['id'] == n['id']))] = n; print('↻', n['id'])
    else:
        ev.append(n); print('+', n['id'])

d['generated_at'] = '2026-12-17T14:30:00Z'
d['build'] = 'inc19-20261217'
d['counts'] = {'events': len(ev), 'by_type': dict(Counter(e.get('type') for e in ev)),
               'with_discounts': sum(1 for e in ev if e.get('discounts'))}
json.dump(d, io.open(P, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
print('events:', len(ev), '| by_type:', d['counts']['by_type'])
print('SAVED')
