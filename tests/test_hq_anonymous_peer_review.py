import unittest
from scripts.hq_anonymous_peer_review import compile_reports, validate
def event(author="Claude",reviewer="Gemini"):
 return {"task_id":"TASK-1","author":author,"authenticated_reviewer":reviewer,
 "identity_verified":True,"scores":{"goal":21,"correctness":23,"ux":18,"security":15,"efficiency":13},
 "evidence":"https://github.com/edwardlim1004/demo/pull/5","reason":"Reproducible evidence and acceptance test report."}
class TestReview(unittest.TestCase):
 def test_no_self_score(self):
  with self.assertRaises(ValueError):validate(event(reviewer="Claude"))
 def test_helper_cannot_score_contributed_output(self):
  x=event(author="Claude",reviewer="Gemini");x["helpers"]=["Gemini"]
  with self.assertRaises(ValueError):validate(x)
 def test_open_collaboration_not_restricted(self):
  x=event(author="Claude",reviewer="ChatGPT");x["helpers"]=["Gemini"]
  self.assertEqual(validate(x),90)
 def test_reject_unverified(self):
  e=event();e["identity_verified"]=False
  with self.assertRaises(ValueError):validate(e)
 def test_private_real_names(self):
  owner,public=compile_reports([event()])
  self.assertEqual(owner["verified_reviews"][0]["reviewer"],"Gemini")
  self.assertNotIn("authenticated_reviewer",str(public))
  self.assertNotIn("reviewed_at",str(public))
 def test_small_counts_hidden(self):
  _,public=compile_reports([event()])
  self.assertIsNone(public["results"]["Claude"]["mean_score"])
 def test_aggregate_only_after_two_reviewers(self):
  e=[event(reviewer="Gemini") for _ in range(4)]
  _,pub=compile_reports(e)
  self.assertIsNone(pub["results"]["Claude"]["mean_score"])
  e[-1]=event(reviewer="ChatGPT")
  _,pub=compile_reports(e)
  self.assertEqual(pub["results"]["Claude"]["mean_score"],90.0)
  self.assertNotIn("authenticated_reviewer",str(pub))
  self.assertNotIn("ChatGPT",str(pub["results"]["Claude"]))
 def test_artifact_scoped_review_allowed(self):
  x=event(author="Claude",reviewer="Gemini")
  x["helpers"]=["Gemini"]
  x["artifact_contributors"]=["Claude","ChatGPT"]
  x["contributor_provenance_verified"]=True
  self.assertEqual(validate(x),90)
 def test_all_three_contributors_no_internal_independent_score(self):
  for reviewer in ("Claude","Gemini","ChatGPT"):
   x=event(author="Claude",reviewer=reviewer)
   x["artifact_contributors"]=["Claude","Gemini","ChatGPT"]
   x["contributor_provenance_verified"]=True
   with self.assertRaises(ValueError):validate(x)
 def test_unverified_contributor_scope_rejected(self):
  x=event(author="Claude",reviewer="Gemini")
  x["artifact_contributors"]=["Claude"]
  with self.assertRaises(ValueError):validate(x)
 def test_invalid_score(self):
  x=event();x["scores"]["goal"]=26
  with self.assertRaises(ValueError):validate(x)
if __name__=="__main__":unittest.main()
