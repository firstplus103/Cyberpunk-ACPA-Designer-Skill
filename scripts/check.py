"""Arithmetic audit for one CP2020 ACPA load state. Python 3.9+, stdlib only."""
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import json
import sys

PARTS = ('头', '右臂', '左臂', '右腿', '左腿', '躯干')
SOURCE = (Path(__file__).resolve().parents[1] / 'references' / '组成部分.txt').read_text(encoding='utf8').splitlines()


def table(first, last):
    rows = [line.replace(',', '').split(' | ') for line in SOURCE[first-1:last]]
    return {int(r[0]): r for r in rows}


def sib_base(cap, mass):
    whole = cap // mass
    return whole - 1 + int(whole > 0 and (cap % mass) * 5 >= mass * 4)


def number(value, low=0):
    n = D(str(value))
    if not n.is_finite() or n < low:
        raise ValueError(f'数值越界: {value}')
    return n


def audit(d):
    errors = []
    s, sp = d['STR'], d['SP']
    if s < 20:
        raise ValueError('仅核算目录高级骨架 STR20–52')
    _, tough, _, cap, carry, frame, price = table(57, 68)[s]
    _, armor, shell = table(78, 83)[sp]
    cap, carry, frame, price = map(D, (cap, carry, frame, price))
    if d.get('苏制', False):
        frame *= D('1.5')
        price *= D('.9')
    stealth = d.get('隐身', False)
    if stealth:
        cap *= D('.9')
    if sp > 2*s:
        errors.append('外壳SP超过2×STR')
    head = 1 if s <= 20 else 2 if s <= 37 else 3
    slots = {}
    for p, size in zip(PARTS, (head, head+1, head+1, head+1, head+1, head+2)):
        slots[p+'内'] = D(size)
        slots[p+'外'] = D(max(0, size-1-int(stealth)))
    mass = frame + D(armor) + number(d['驾驶员kg'], 1)
    cost = price + D(shell)
    carried = D(0)
    ids = set()
    for item in d['清单']:
        name = item['编号']
        if not name or name in ids:
            raise ValueError(f'编号缺失或重复: {name}')
        ids.add(name)
        kg = number(item['kg'])
        mass += kg
        cost += number(item['eb'], -2000)
        pos = item['位置']
        if pos == '手持':
            carried += kg
            continue
        if not pos or any(k not in slots for k in pos):
            raise ValueError(f'{name} 位置无效')
        if len({k[-1] for k in pos}) > 1 or (len(pos)>1 and not item.get('跨区依据')):
            errors.append(name+' 混用内外或缺少跨区依据')
        for k, v in pos.items():
            slots[k] -= number(v)
        if any(k.endswith('外') for k in pos) and item['可卸']:
            carried += kg
    errors.extend(k+'超槽' for k,v in slots.items() if v < 0)
    if mass > cap:
        errors.append('超总承载量')
    if carried > carry:
        errors.append('超携带等级')
    base = sib_base(cap, mass)
    sib = base + number(d['界面SIB'], -6)
    actual = sib - (2 if carried > carry/2 else 0)
    run = (actual + number(d['MA'])) * 3
    if run <= 0:
        errors.append('奔跑距离非正，需裁定')
    punch = (D(s)/9).to_integral_value(rounding=ROUND_HALF_UP)
    discount = {'单件':D(1), '大量':D('.9'), '巨量':D('.8')}[d['生产']]
    return {'算术问题':errors, '骨架kg':frame, '外壳kg':D(armor), '韧性':int(tough),
            '六区原始SDP':dict(zip(PARTS,[D(s)*n/4 for n in (1,1,1,2,2,3)])), '余槽':slots,
            '规则满载kg':mass, '有效承载kg':cap, '承载余量kg':cap-mass, '携带kg':carried,
            '携带等级kg':carry, '免罚余量kg':carry/2-carried, '承载比':cap/mass,
            '基础SIB':base, '设计SIB':sib, '携带后SIB':actual, '跑m每轮':run,
            '动跳水平/垂直m':[run/4,run/12], '静跳水平/垂直m':[run/6,run/18],
            '拳/踢/碾压D10':[punch,(punch*D('1.5')).to_integral_value(rounding=ROUND_HALF_UP),punch+1],
            '折前eb':cost,'折后eb':cost*discount}


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf8')
    data = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'), parse_float=D)
    result = audit(data)
    print(json.dumps(result, ensure_ascii=False, default=str, indent=2))
    sys.exit(int(bool(result['算术问题'])))
