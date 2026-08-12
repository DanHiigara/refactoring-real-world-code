DISCOUNTS={'VIP':0.15,'STAFF':0.25}

def checkout(customer_type,items,coupon=None):
 total=0
 for x in items:
  if x.get('qty',0)<0: raise ValueError('negative qty')
  total += x['price']*x.get('qty',1)
 if customer_type in DISCOUNTS: total=total*(1-DISCOUNTS[customer_type])
 if coupon=='SAVE10': total-=10
 if total<0: total=0
 tax=total*0.15
 return {'subtotal':round(total,2),'tax':round(tax,2),'total':round(total+tax,2)}
