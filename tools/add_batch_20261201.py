#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-01 增量十六轮:2 事件(圣安德鲁日贴花 / 龙息战车 T-34-85(TPO-50))。
来源:官方新闻 en_10350/10351 + zh_2905/2906(标题官方原文;正文 EN 与 zh 全文核实,译名取自 zh 官方文)。
背景:哨兵 2026-12-01 04:53 报新 2 篇,均为库内已有先例的真活动(节假日贴花任务类见 special_202611_d/e;
攒分阶段领奖类见 special_202611_f)。幂等:↻ 按 id 整条替换。"""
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
 'id': 'special_202611_h', 'type': 'special',
 'name_zh': '庆祝圣安德鲁日,3 款苏格兰主题贴花开放获取',
 'name_en': 'Three Decals for St. Andrew\'s Day!',
 'bp_season': None,
 'start': '2026-11-30T11:00:00Z', 'end': '2026-12-03T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'From November 30th (11:00 GMT) until December 3rd (11:00 GMT)',
 'dm_event': None,
 'vehicles': [],
 'awards': [
   '「直到最后!」(Ad Extremum!)贴花——英国皇家空军第 550 中队徽标',
   '「苏格兰的诅咒」(Curse of Scotland)贴花——英属印度陆军第 7 轻骑兵团标语',
   '「苏格兰圣安德鲁十字旗」(Scottish Saltire)贴花返场:金鹰直购(昵称→贴花→通用→World Flags)',
 ],
 'discounts': [], 'deadlines': [],
 'sub_events': [
   {'name': '「直到最后!」贴花任务', 'start': '2026-11-30T11:00:00Z', 'end': '2026-12-03T11:00:00Z',
    'note': '用英国 III 级及以上飞机取得 3,000 任务分;完成后手动领取;贴花位于 英国→空军 自定义分类'},
   {'name': '「苏格兰的诅咒」贴花任务', 'start': '2026-11-30T11:00:00Z', 'end': '2026-12-03T11:00:00Z',
    'note': '用英国 III 级及以上地面载具取得 3,000 任务分;完成后手动领取;贴花位于 英国→陆军 自定义分类'},
 ],
 'tasks': ('两项贴花任务并行:①英国 III 级及以上飞机 3,000 任务分→「直到最后!」贴花;②英国 III 级及以上地面载具 3,000 任务分→「苏格兰的诅咒」贴花。'
           '随机战斗均可(守卫模式除外);进度在 昵称→成就→节假日→圣安德鲁日 查看;完成后需手动领取。'),
 'notes': ('苏格兰传统节日圣安德鲁日的年度贴花活动(库内 2023/2024 年均有收录,今年由「金鹰购旗」扩为「两枚史实贴花任务+旗返场」。'
           '①「直到最后!」=兰开斯特 B Mk III ED905(绰号"不顾一切向前冲")的机徽,苏格兰籍飞行员大卫·"乔克"·肖驾驶,'
           '先后服役于第 103/166/550 中队、1944-11-02 完成第 100 次作战任务,幸存至欧战结束后于 1945-08-20 训练事故报废;'
           '拉丁铭文 Ad Extremum 意为"直到最后",徽章戏仿英式贵族纹章。②「苏格兰的诅咒」=第 7 轻骑兵团斯图亚特指挥车标语:'
           '该车 1942 年缅甸战役中是英军第 7 装甲旅唯一成功撤离的坦克(卢埃林-帕尔默少校用渡轮拖过钦敦江),'
           '1944 年反攻时又率先渡回同一条河;外号致敬 1745 年詹姆斯党起义领袖查尔斯·爱德华·斯图亚特。'),
 'sources': {'en': ['https://warthunder.com/en/news/10350'], 'zh': ['https://warthunder.com/zh/news/2905']},
}

n2 = {
 'id': 'special_202612_b', 'type': 'special',
 'name_zh': '龙息战车:中国 T-34-85/TPO-50 喷火坦克出击',
 'name_en': 'Get the T-34-85 (TPO-50) in the Dragon Tank event!',
 'bp_season': None,
 'start': '2026-12-02T11:00:00Z', 'end': '2026-12-14T11:00:00Z', 'end_precision': 'hour',
 'end_raw': 'From December 2nd (11:00 GMT) until December 14th (11:00 GMT)',
 'dm_event': '2026_12_tank',
 'vehicles': [V('cn_t_34_85_tpo_50', 'T-34-85/TPO-50', 'T-34-85 (TPO-50)')],
 'awards': [
   '阶段奖励:1/3 阶段=奖励物资箱;2/4 阶段=「龙息战车」标语/「火龙」贴花(随机其一);5 阶段=「烈焰飞腾」资料头像边框;6 阶段=T-34-85/TPO-50 兑换券(不可交易)',
   '物资箱内容(随机其一):5-10 万银狮/银狮或研发点加成卡/随机任务合同与作战指令/通用备用载具 1-3 份/已购载具的随机涂装/1 天高级账号',
 ],
 'discounts': [], 'deadlines': [],
 'sub_events': [
   {'name': '阶段任务(每 2 天刷新)', 'start': '2026-12-02T11:00:00Z', 'end': '2026-12-14T11:00:00Z',
    'note': '每阶段 35,000 任务分;刷新日 12-04/06/08/10/12 各 11:00 GMT 解锁新阶段;完成后手动领取(昵称→成就→龙息战车→领取奖励)'},
   {'name': '「兑换券强化」并行任务', 'start': '2026-12-02T11:00:00Z', 'end': '2026-12-14T11:00:00Z',
    'note': '同期累计 500,000 任务分得「兑换券强化」道具(分数与阶段任务共享);道具有效期至 2026-12-18 11:00 GMT,过期前可把载具兑换券转为可交易(转后 6 天方可上架市场)或兑换为战券'},
 ],
 'tasks': ('陆战攒分活动(与 special_202611_f 海岸卫队同机制):III 级及以上地面载具在街机/历史/全真随机战斗取任务分,'
           '每 35,000 分解锁一阶(共 6 阶);I-II 级活动载具(资料卡带活动名者)也可参与;得分系数随模式与载具最高等级浮动,战后结算。'
           '未完成阶段可用金鹰补买,带阶段折扣:进度 85% 价减半、95% 价为 1/5(例:30,000 分时 349 金鹰、33,500 分时 139 金鹰)。'),
 'notes': ('T-34-85/TPO-50=中国在 T-34-85 炮塔两侧加挂 TPO-50 重型喷火器的特化型(III 级高级中型坦克,BR 5.7,带价 1750 金鹰):'
           '12 具燃料罐与炮盾刚性连接可随主炮俯仰,对敞篷载具(自行火炮/防空炮)尤其高效,其余性能仍是 III 级中坦中上游。'
           '上游 datamine 活动标签 2026_12_tank;载具已随 wtapi 2.61.0.55 入库(cn_t_34_85_tpo_50,高级/礼包身份,与 BP 车 S-706 同类先例)。'
           '官方文 11-30 发布,哨兵 12-01 04:53 报新;2026-12-01 增量十六轮补录。'),
 'sources': {'en': ['https://warthunder.com/en/news/10351'], 'zh': ['https://warthunder.com/zh/news/2906']},
}

for n in (n1, n2):
    if n['id'] in exist:
        ev[ev.index(next(e for e in ev if e['id'] == n['id']))] = n; print('↻', n['id'])
    else:
        ev.append(n); print('+', n['id'])

d['generated_at'] = '2026-12-01T13:00:00Z'
d['build'] = 'inc16-20261201'
d['counts'] = {'events': len(ev), 'by_type': dict(Counter(e.get('type') for e in ev)),
               'with_discounts': sum(1 for e in ev if e.get('discounts'))}
json.dump(d, io.open(P, 'w', encoding='utf-8', newline=''), ensure_ascii=False, indent=1)
print('events:', len(ev), '| by_type:', d['counts']['by_type'])
print('SAVED')
