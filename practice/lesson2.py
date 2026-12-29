from datetime import date, timedelta, datetime

d1 = date(2026, 12, 1)
d2 = date(2026, 12, 20)

gap = d2 - d1                     # subtracting two dates gives a timedelta  
print(gap)                    
print(gap.days)                    # 19

print(d2 + timedelta(days=28))     # 2027-01-17

print(d2.strftime("%d %b %Y"))     # 20 Dec 2026  (date -> text)

text = "20-12-2026 10:30:00"
parsed = datetime.strptime(text, "%d-%m-%Y  %H:%M:%S").date()   # text -> date
print(type(parsed))
"""=========================================================="""

purchases = [
    {"item": "jaggery", "price": 90, "date": date(2026, 12, 1)},
    {"item": "jaggery", "price": 95, "date": date(2026, 12, 20)},
    {"item": "rice", "price": 600, "date": date(2026, 12, 5)},
    {"item": "jaggery", "price": 95, "date": date(2026, 12, 30)},
]

def dates_for(purchases,item):
    dates=[]
    for p in purchases:
        if p['item']==item:
            dates.append(p["date"])
    dates.sort()
    return dates

def average_gap(purhcases,item):
    dates=dates_for(purchases,item)
    if len(dates)<2:
        return None
    gaps=[]
    for i in range(1,len(dates)):
        gaps.append((dates[i]-dates[i-1]).days)
    return sum(gaps) / len(gaps)

def next_purchase_date(purchases, item):
    days=average_gap(purchases, item)
    if days is None:
        return None
    lastdate = dates_for(purchases,item)[-1]
   
    return lastdate + timedelta(round(days))

print(next_purchase_date(purchases, 'jaggery'))  # Should print 2027-01-13