"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
from decimal import Decimal,InvalidOperation

def duration(target,strict=None):
    if type(target) is not int or target<=0:raise ValueError('Positive whole preferred minutes required.')
    hard=Decimal(target)*Decimal('1.2')*60
    if strict is not None:
        if isinstance(strict,bool):raise ValueError('Invalid explicit maximum.')
        try:value=Decimal(str(strict))
        except InvalidOperation:raise ValueError('Invalid explicit maximum.') from None
        if not value.is_finite() or value<=0:raise ValueError('Invalid explicit maximum.')
        hard=min(hard,value*60)
    return {'preferred_minutes':target,'maximum_seconds':str(hard),'explicit_strict_minutes':strict,
        'mode':'owner-authorised synthetic Stage8 preferred-plus20pct scenario',
        'source':'Latest Stage8 instruction explicitly applies flexibility to new experimental profiles only; historical hard limits unchanged.',
        'no_minimum_duration':True,'target_is_not_maximum':True}
