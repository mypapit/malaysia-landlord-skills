"""Indicative MYR amounts. See references/costs.md for the scope and authorities."""
import argparse
import json
from decimal import Decimal as D, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
from datetime import date


def amount(s):
    try:
        n = D(s)
        if n.is_finite() and 0 <= n <= 10**12 and n == n.quantize(D('.01')):
            return n
    except InvalidOperation:
        pass
    raise argparse.ArgumentTypeError('Use a non-negative amount with at most two decimal places')


def cash(n):
    return D(n).quantize(D('.01'), rounding=ROUND_HALF_UP)


SERVICES = ('electricity', 'water', 'iwk')


def rent_item(rent, months, fixed):
    if months is not None:
        return dict(basis="months of rent", months=months, monthly_rent=rent,
                    amount=cash(rent * months))
    if fixed is not None:
        return dict(basis="fixed MYR", amount=cash(fixed),
                    equivalent_months_approx=cash(fixed / rent))
    return dict(basis="unconfirmed", amount=None)


def payment_details(a, result, notes):
    security = rent_item(a.rent, a.security_months, a.security)
    utility = rent_item(a.rent, a.utility_months, a.utility)
    advance = rent_item(a.rent, a.advance_months, a.advance)
    covered = a.utility_covers
    if covered and len(set(covered)) != len(covered):
        raise ValueError('List each covered service only once.')
    utility['covered_services'] = covered
    if utility['amount'] and not covered:
        notes.append('Confirm which bills the landlord-held utility deposit secures.')
    deposits = [security['amount'], utility['amount'], a.other]
    total = None if None in deposits else cash(sum(deposits))
    move = dict(payer='tenant', recipient='landlord', security=security, utilities=utility,
                other_deposits=a.other, refundable_deposits_before_deductions=total,
                advance_rent=advance, gross_before_credits=None)
    result['monthly_rent'] = dict(payer='tenant', recipient='landlord', amount=a.rent,
                                  note='Credit prepaid rent to its period. Do not charge it twice.')
    result['move_in'] = move
    # Preserve the original output keys for existing callers.
    result.update(security=security['amount'], utilities=utility['amount'],
                  other_deposits=a.other, advance_rent=advance['amount'])
    if total is not None and advance['amount'] is not None:
        gross = cash(total + advance['amount'])
        move['gross_before_credits'] = result['move_in_before_costs'] = gross
    else:
        notes.append('Unspecified move-in amounts are unknown. No complete move-in total.')

    bills = {s: getattr(a, s+'_arrears') for s in SERVICES if getattr(a, s+'_arrears') is not None}
    if not bills and a.utility_held is None:
        return
    if not covered or set(bills) != set(covered):
        raise ValueError('For settlement specify --utility-covers and net arrears for each covered service only. Use 0 for a confirmed zero.')
    held = a.utility_held if a.utility_held is not None else utility['amount']
    if held is None:
        raise ValueError('Confirm the utility deposit still held using --utility-held.')
    if a.utility_held is None:
        notes.append('Settlement assumes the original utility deposit remains fully held.')
    due = cash(sum(bills.values()))
    applied = min(held, due)
    result['utility_settlement'] = dict(
        net_arrears_by_service=bills, eligible_arrears=due, deposit_held=held,
        deposit_applied=applied, tenant_shortfall=cash(due-applied),
        shortfall_recipient='provider if unpaid, or landlord for documented sums already paid',
        landlord_refund_to_tenant=cash(held-applied))
    notes.append('Final settlement assumes verified tenant charges and authorised deductions from a pooled deposit. Never collect twice.')


def estimate(a):
    annual = a.rent * 12
    blocks = int((annual / 250).to_integral_value(rounding=ROUND_CEILING))
    rate = 1 if a.months <= 12 else 3 if a.months <= 36 else 5 if a.months <= 60 else 7
    original = max(10, blocks * rate)
    copies = a.copies * 10
    result = dict(currency="MYR", execution=a.signed.isoformat(), rent=a.rent, term_months=a.months,
                  annual_basis=annual, blocks=blocks, rate=rate, original=original,
                  counterpart_count=a.copies, counterparts=copies, duty=original+copies)
    notes = ['Fixed rent only. Confirm current law, instrument, reliefs and who pays each item.']
    result['stamp_duty'] = dict(
        recipient='LHDN / HASiL', original=dict(default_payer='tenant', amount=original),
        counterparts=dict(default_payer='landlord', count=a.copies, amount=copies),
        total=original+copies)
    if a.kind == 'tenancy' and a.months > 36:
        raise ValueError('Over 36 months: verify lease status and registration. Use duty-only pending review.')
    if a.kind == 'duty-only':
        notes.append('No legal fee, service tax or disbursements included.')
    else:
        factor = 2 if a.kind == 'lease' else 1
        if a.rent <= 10000:
            low = high = max(D(500), a.rent * D('.30')) * factor
            if a.renewal:
                low = high = max(D(500) * factor, low / 2)
        else:
            if a.renewal:
                raise ValueError('Obtain the solicitor’s applicable scale and minimum for this renewal.')
            low, high = [a.rent * factor * f for f in (D('.15'), D('.25'))]
        result['scale'] = a.kind
        result['qualifying_landlord_renewal'] = a.renewal
        result['sst_percent'] = a.sst
        result['disbursements'] = a.extras
        if a.sst is None:
            notes.append('SST unconfirmed and excluded.')
        if a.extras is None:
            notes.append('Unquoted disbursements excluded.')
        firm = dict(client=a.solicitor_client or ('landlord' if a.renewal else 'unconfirmed'),
                    recipient='law firm', disbursements=a.extras, sst_percent=a.sst)
        result['legal_invoice'] = firm
        for label, fee in [('low', low), ('high', high)]:
            fee = cash(fee)
            tax = None if a.sst is None else cash(fee*a.sst/100)
            subtotal = cash(fee+(tax or 0)+(a.extras or 0))
            firm[label] = dict(fee=fee, service_tax=tax, known_subtotal=subtotal)
            result[label] = dict(fee=fee, service_tax=tax,
                                 signing_subtotal=cash(original+copies+subtotal))
    payment_details(a, result, notes)
    result['notes'] = notes
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--rent', type=amount, required=True)
    p.add_argument('--months', type=int, required=True)
    p.add_argument('--signed', type=date.fromisoformat, required=True)
    p.add_argument('--copies', type=int, required=True)
    p.add_argument('--kind', choices=['tenancy', 'lease', 'duty-only'], required=True)
    p.add_argument('--renewal', action='store_true', help='Confirmed qualifying landlord renewal only')
    p.add_argument('--solicitor-client', choices=['landlord', 'tenant'])
    for key in ('security', 'utility', 'advance'):
        group = p.add_mutually_exclusive_group()
        group.add_argument('--'+key+'-months', type=amount, help='Multiple of monthly rent')
        group.add_argument('--'+key, type=amount, help='Fixed amount in RM')
    p.add_argument('--utility-covers', choices=SERVICES, nargs='+', help='Agreed pooled deposit coverage')
    p.add_argument('--utility-held', type=amount, help='Actual remaining utility deposit at settlement in RM')
    for service in SERVICES:
        p.add_argument('--'+service+'-arrears', type=amount, help='Verified eligible net arrears in RM')
    for key in ('other', 'sst', 'extras'):
        p.add_argument('--'+key, type=amount)
    args = p.parse_args()
    if not args.rent or args.months < 1 or args.copies < 0 or (args.sst or 0) > 100:
        p.error('Check positive rent and months, non-negative copy count and SST from 0 to 100.')
    if args.signed < date(2025, 1, 1):
        p.error('Historical instrument: look up the law in force at execution.')
    if args.renewal and args.solicitor_client == 'tenant':
        p.error('The landlord renewal adjustment does not apply to the tenant.')
    if args.kind == 'duty-only' and (args.renewal or args.solicitor_client or args.sst is not None or args.extras is not None):
        p.error('Do not mix duty-only with fee options.')
    try:
        print(json.dumps(estimate(args), indent=2, default=lambda n: format(n, '.2f')))
    except ValueError as err:
        p.error(str(err))
