from decimal import Decimal
from refactor_case.legacy import checkout
from refactor_case.domain import LineItem
from refactor_case.service import PricingService

def test_refactor_preserves_representative_behavior():
 items=[{'price':100,'qty':2},{'price':50,'qty':1}]
 old=checkout('VIP',items,'SAVE10')
 new=PricingService().checkout('VIP',[LineItem(Decimal(str(i['price'])),i['qty']) for i in items],'SAVE10')
 assert old=={'subtotal':float(new.subtotal),'tax':float(new.tax),'total':float(new.total)}

def test_refactor_rejects_negative_prices():
 import pytest
 with pytest.raises(ValueError): PricingService().checkout('NORMAL',[LineItem(Decimal('-1'),1)])
