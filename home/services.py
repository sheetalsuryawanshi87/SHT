from datetime import timedelta

from .models import Purchase


def dates_for(item):
    return list(
        Purchase.objects.filter(item_name__iexact = item.strip())
        .order_by("purchase_date")
        .values_list("purchase_date", flat=True)
    )


def average_gap(item):
    dates = dates_for(item)
    if len(dates) < 2:
        return None
    gaps = []
    for i in range(1, len(dates)):
        gaps.append((dates[i] - dates[i - 1]).days)
    return sum(gaps) / len(gaps)


def next_purchase_date(item):
    gap = average_gap(item)
    if gap is None:
        return None
    return dates_for(item)[-1] + timedelta(days=round(gap))
