import unittest
from tracker import latest
class Tests(unittest.TestCase):
    def test_latest(self):
        with open('sample.jsonl') as f: self.assertEqual(latest(f)['ABC123']['lat'],13.1)
    def test_invalid(self):
        with self.assertRaises(ValueError): latest(['{"icao":"ABC123","lat":91,"lon":0,"timestamp":1}'])
