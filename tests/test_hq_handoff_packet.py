import unittest
from scripts.hq_handoff_packet import validate_packet
def sample():
 return dict(task_id="T1",artifact_id="MODULE-A",task_goal="Improve web",input_sources=["https://github.com/edwardlim1004/demo"],
 last_verified_sha="a"*40,last_successful_ci_url="https://github.com/edwardlim1004/demo/actions/runs/1234",
 tests_passed=["unit"],verified_facts=["test passed"],hypotheses_to_revalidate=["unconfirmed assumption"],known_failures=[],
 unattempted=["documentation"],owner_before="ChatGPT",backup="Claude",handoff_reason="TIMEOUT",
 event_id="E1",lease_epoch=2,status="HANDOFF_REQUESTED")
class TestHandoff(unittest.TestCase):
 def test_valid_packet_not_execution(self):self.assertFalse(validate_packet(sample())["authorized_execution"])
 def test_conflict(self):
  x=sample();x["backup"]="ChatGPT"
  with self.assertRaises(ValueError):validate_packet(x)
 def test_unverified_commit(self):
  x=sample();x["last_verified_sha"]="main"
  with self.assertRaises(ValueError):validate_packet(x)
 def test_secret(self):
  x=sample();x["access_token"]="NOT_ALLOWED"
  with self.assertRaises(ValueError):validate_packet(x)
 def test_no_auto_approved_status(self):
  x=sample();x["status"]="APPROVED"
  with self.assertRaises(ValueError):validate_packet(x)
 def test_epoch(self):
  x=sample();x["lease_epoch"]=True
  with self.assertRaises(ValueError):validate_packet(x)
if __name__=="__main__":unittest.main()
