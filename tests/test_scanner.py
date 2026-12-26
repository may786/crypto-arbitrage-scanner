import unittest
from decimal import Decimal as D
from datetime import datetime, timedelta, timezone
from scanner import Quote, scan

class ScannerTest(unittest.TestCase):
    def setUp(self): self.now = datetime.now(timezone.utc)
    def quote(self,name,bid,ask,fee="10",age=0,symbol="BTC/USD"):
        return Quote(name,symbol,D(bid),D(ask),D(fee),self.now-timedelta(seconds=age))
    def test_fee_adjusted_spread(self):
        result = scan([self.quote("A","99","100"),self.quote("B","102","103")],self.now)
        self.assertEqual(result[0]["profit"],"1.80")
    def test_fees_eliminate_spread(self):
        self.assertEqual(scan([self.quote("A","99","100","100"),self.quote("B","101","102","100")],self.now),[])
    def test_stale_and_cross_symbol(self):
        self.assertEqual(scan([self.quote("A","99","100"),self.quote("B","110","111",age=31),self.quote("C","120","121",symbol="ETH/USD")],self.now),[])
    def test_invalid_bid(self):
        with self.assertRaises(ValueError): self.quote("A","102","100")
    def test_invalid_quantity(self):
        with self.assertRaises(ValueError): scan([],self.now,quantity=D("0"))
if __name__ == "__main__": unittest.main()
