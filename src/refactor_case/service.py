from decimal import Decimal
from .domain import LineItem,Receipt,money
DISCOUNTS={'VIP':Decimal('0.15'),'STAFF':Decimal('0.25')}
class PricingService:
 def __init__(self,tax_rate=Decimal('0.15')): self.tax_rate=tax_rate
 def checkout(self,customer_type:str,items:list[LineItem],coupon:str|None=None)->Receipt:
  subtotal=sum((i.amount() for i in items),Decimal('0'))
  subtotal *= Decimal('1')-DISCOUNTS.get(customer_type,Decimal('0'))
  if coupon=='SAVE10': subtotal-=Decimal('10')
  subtotal=max(Decimal('0'),subtotal); tax=subtotal*self.tax_rate
  return Receipt(money(subtotal),money(tax),money(subtotal+tax))
