# SPDX-License-Identifier: MIT
import csv
import unittest
from main import setup, measure, row, HEADER

class Bus:
    def __init__(self, value=None):
        self.value = value
        self.writes = []
    def writeto_mem(self,*args):
        self.writes.append(args)
    def readfrom_mem(self,*args):
        assert args == (0x10,0x04,2)
        if self.value is None:
            raise OSError("no device")
        return self.value

class BenchTests(unittest.TestCase):
    def test_setup_bytes(self):
        for bus in (Bus(), Bus()):
            setup(bus)
            self.assertEqual(bus.writes, [(16,0,bytes([0,19])),(16,3,bytes(2))])
    def test_byte_order(self):
        self.assertEqual(measure(Bus(bytes([0x34,0x12]))),(4660,"ok"))
    def test_full_scale(self):
        self.assertEqual(measure(Bus(bytes([255,255]))),(65535,"full_scale"))
    def test_missing_sensor(self):
        self.assertEqual(measure(Bus()),("","read_error"))
    def test_short_read(self):
        self.assertEqual(measure(Bus(bytes([3]))),("","read_error"))
    def test_zero_is_valid(self):
        self.assertEqual(measure(Bus(bytes(2))),(0,"ok"))
    def test_csv_schema(self):
        r=next(csv.DictReader([HEADER,row(1000,3,(800,"ok"),("","read_error"))]))
        self.assertEqual((r["a_raw"],r["b_raw"],r["b_state"],r["read_span_ms"]),("800","","read_error","3"))

if __name__ == "__main__":
    unittest.main()
