# Created and owned by Shoukhin.
import unittest,copy,json
from tool import run
E=json.loads("{\"layout\":\"raidz2\",\"disks\":[1000,1000,2000,1000]}")
class Tests(unittest.TestCase):
    def bad(self,d):
        with self.assertRaises((ValueError,TypeError,KeyError)):run(d)
    def test_raidz2(self):
        self.assertEqual(run(E)["modeled_usable_bytes"],2000)
    def test_unused(self):
        self.assertEqual(run(E)["unused_mixed_size_bytes"],1000)
    def test_stripe(self):
        self.assertEqual(run(dict(E,layout="stripe"))["modeled_usable_bytes"],5000)
    def test_mirror(self):
        self.assertEqual(run(dict(E,layout="mirror"))["modeled_usable_bytes"],1000)
    def test_conservation(self):
        r=run(E);self.assertEqual(r["raw_bytes"],r["modeled_usable_bytes"]+r["redundancy_bytes"]+r["unused_mixed_size_bytes"])
    def test_invalid(self):
        self.bad(dict(E,disks=[1,2]));self.bad(dict(E,disks=[0,1,2]))
