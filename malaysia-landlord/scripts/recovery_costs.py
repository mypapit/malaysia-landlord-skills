"""Compare cash and opportunity costs for a tenancy dispute. See references/recovery-risk.md."""
import argparse
import json
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

ROUTES = ('court', 'handover', 'no_reply', 'defended', 'adverse')


def number(x, label, maximum=D('1000000000')):
    if type(x) not in (D, int) or not 0 <= x <= maximum:
        raise ValueError(f'{label}: enter a nonnegative JSON number up to {maximum}')
    return D(x)


def money(n):
    return format(n.quantize(D('0.01'), rounding=ROUND_HALF_UP), 'f')


def fields(data, required, optional=()):
    if not isinstance(data, dict) or not set(required) <= data.keys() <= set(required) | set(optional):
        raise ValueError(f'Required keys: {tuple(required)}. Optional keys: {tuple(optional)}.')


def items(data):
    if not isinstance(data, dict):
        raise ValueError('Itemise expenses and recoveries by name.')
    return sum((number(v, k) for k, v in data.items()), D(0))


def compare(data):
    fields(data, ('monthly_loss', *ROUTES), ('sensitivity',))
    rate = number(data['monthly_loss'], 'monthly_loss')
    costs = {}
    report = {'monthly_loss': money(rate), 'outcomes': {}, 'sensitivity': []}
    for name in ROUTES:
        branch = data[name]
        fields(branch, ('months', 'cash'), ('recoveries', 'other_loss', 'days'))
        months = number(branch['months'], 'months', 1200)
        cash = items(branch['cash'])
        recovered = items(branch.get('recoveries', {}))
        other = items(branch.get('other_loss', {}))
        lost = rate * months + rate * number(branch.get('days', 0), 'days', 36500) / 30
        costs[name] = cash + lost + other - recovered
        report['outcomes'][name] = dict(gross_cash=money(cash), recoveries=money(recovered),
            lost_use=money(lost), other_loss=money(other), net_cost=money(costs[name]))
    court, early, silent, defence, adverse = [costs[k] for k in ROUTES]
    if not isinstance(data.get('sensitivity', []), list):
        raise ValueError('sensitivity must be an array')
    for case in data.get('sensitivity', []):
        fields(case, ('challenge_pct', 'adverse_if_challenged_pct'), ('handover_pct',))
        q = number(case['challenge_pct'], 'challenge_pct', 100) / 100
        risk = number(case['adverse_if_challenged_pct'], 'adverse_if_challenged_pct', 100) / 100
        base = (1-q)*silent + q*((1-risk)*defence+risk*adverse)
        row = dict(challenge_pct=money(q*100), adverse_if_challenged_pct=money(risk*100),
                   max_handover_pct=money((1-q)*100))
        if silent == early:
            row['comparison'] = 'independent of handover probability'
            row['staged_minus_court'] = money(base-court)
        else:
            threshold = (base-court)/(silent-early)
            row['break_even_handover_pct'] = money(100*threshold)
            row['attainable'] = 0 <= threshold <= 1-q
            row['staged_cheaper_when'] = 'above threshold' if silent > early else 'below threshold'
        if 'handover_pct' in case:
            p = number(case['handover_pct'], 'handover_pct', 100) / 100
            if p+q > 1:
                raise ValueError('Handover and challenge probabilities together cannot exceed 100%.')
            expected = base - p*(silent-early)
            row.update(handover_pct=money(100*p), no_reply_pct=money(100*(1-p-q)),
                       expected_staged_cost=money(expected), savings_vs_court=money(court-expected))
        report['sensitivity'].append(row)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scenario', nargs='?', type=Path, help='UTF-8 JSON file, or provide JSON on stdin')
    args = parser.parse_args()
    try:
        raw = args.scenario.read_text(encoding='utf-8-sig') if args.scenario else sys.stdin.read()
        result = compare(json.loads(raw, parse_float=D))
    except (ValueError, TypeError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
