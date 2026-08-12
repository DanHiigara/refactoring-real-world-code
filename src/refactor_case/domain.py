from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
D=Decimal

def money(x:Decimal)->Decimal:return x.quantize(D('0.01'),rounding=ROUND_HALF_UP)
@dataclass(frozen=True)
class LineItem:
 price:Decimal
 quantity:int=1
 def amount(self):
  if self.quantity<0: raise ValueError('negative qty')
  if self.price<0: raise ValueError('negative price')
  return self.price*self.quantity
@dataclass(frozen=True)
class Receipt:
 subtotal:Decimal; tax:Decimal; total:Decimal
