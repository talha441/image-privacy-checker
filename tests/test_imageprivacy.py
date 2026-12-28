import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from imageprivacy import analyze_bytes
class T(unittest.TestCase):
 def test_gps(self):self.assertGreaterEqual(analyze_bytes(b'Exif GPS Samsung')['risk_score'],50)
 def test_clean(self):self.assertEqual(analyze_bytes(b'plain')['risk_score'],0)
if __name__=='__main__':unittest.main()
