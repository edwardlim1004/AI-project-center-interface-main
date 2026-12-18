import tempfile
import unittest
from pathlib import Path
from security.hq_gate import Gate, ROLES

class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.keys={r:r*8 for r in ROLES}
        self.now=1000
        self.g=Gate(str(Path(self.tmp.name)/"gate.db"),self.keys,lambda:self.now)
        self.r=dict(action="delete",scope="review",target="file-1",payload_hash="a"*64,request_id="req-1")
    def test_safe(self):
        self.assertEqual(self.g.authorize(self.keys["HQ-001"],dict(self.r,action="read"))["actor"],"HQ-001")
    def test_unknown(self):
        with self.assertRaises(PermissionError): self.g.authorize("fake",self.r)
    def test_self_approval(self):
        with self.assertRaises(PermissionError): self.g.approve(self.keys["HQ-001"],"HQ-001",self.r)
    def test_missing(self):
        with self.assertRaises(PermissionError): self.g.authorize(self.keys["HQ-001"],self.r)
    def test_binding_and_replay(self):
        a=self.g.approve(self.keys["HQ-000"],"HQ-001",self.r)
        for key,r in [(self.keys["HQ-002"],self.r),(self.keys["HQ-001"],dict(self.r,target="other"))]:
            with self.assertRaises(PermissionError): self.g.authorize(key,r,a)
        self.g.authorize(self.keys["HQ-001"],self.r,a)
        with self.assertRaises(PermissionError): self.g.authorize(self.keys["HQ-001"],self.r,a)
    def test_expiry(self):
        a=self.g.approve(self.keys["HQ-000"],"HQ-001",self.r,1)
        self.now+=2
        with self.assertRaises(PermissionError): self.g.authorize(self.keys["HQ-001"],self.r,a)
    def test_observer(self):
        with self.assertRaises(PermissionError): self.g.authorize(self.keys["HQ-004"],dict(self.r,action="create_draft"))
    def test_unknown_action(self):
        with self.assertRaises(PermissionError): self.g.authorize(self.keys["HQ-001"],dict(self.r,action="execute"))
if __name__=="__main__": unittest.main()
