item = "jaggery"        # str  (text)
price = 90.5            # float (decimal number)
quantity = 2            # int  (whole number)
in_stock = True         # bool (True or False)

purchases = [
    {"item": "jaggery", "price": 90, "day": 1},
    {"item": "jaggery", "price": 95, "day": 20},
    {"item": "rice", "price": 600, "day": 5},
     {"item": "jaggery", "price": 95, "day": 30},
]

def gap_in_days(purchases,item):
   res=[]
   for p in purchases:
       if p['item']==item:
         res.append(p['day'])  
   if len(res)<2:
       return None   
   return res[len(res)-1] - res[0]

def purchases_of(purchases, item):
    result = []
    for p in purchases:
        if p["item"] == item:
            result.append(p)
    return result

for p in purchases_of(purchases, "jaggery"):
    print(f"Price: {p['price']}  Day: {p['day']}")

print(gap_in_days(purchases,'rice'))

"""
Write average_gap(purchases, item). For jaggery with days 1, 20, 30 it should return 14.5, and None when there are fewer than two purchases.
"""
def days_for(purchases,item):
    days=[]
    for p in purchases:
        if p['item']==item:
            days.append(p["day"])
    return days

def average_gap(purchases,item):
    days = days_for(purchases,item)
    if len(days) < 2:
        return None
    gaps = []
    for i in range(1, len(days)):
        gaps.append(days[i]-days[i-1])
    return sum(gaps) / len(gaps)

def next_purchase_day(purchases, item):
    days = days_for(purchases,item)
    if len(days) < 2:
        return None
    return max(days) + average_gap(purchases, item)

print(next_purchase_day(purchases, 'jaggery'))  # Should print 14.5

