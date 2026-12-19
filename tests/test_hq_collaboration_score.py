import unittest
from scripts.hq_collaboration_score import evaluate
def record():
 return {"task_id":"DEMO-001","author_ai":"Claude","helper_ai":"Gemini","reviewer_ai":"ChatGPT",
  "benchmark_products":[{"name":n,"url":"https://example.org/"+n,"checked_at":"2026-12-11","scenario":"same"} for n in ("a","b")],
  "help_request":"Check validated schema","help_artifact_url":"https://github.com/edwardlim1004/example/pull/1",
  "baseline":{"test_passed":4},"after":{"test_passed":6},
  "quality_gate":"PASS","independent_review":"PASS","regressions":False,
  "critical_security_issues":False,"core_objective_improved":True}
class Gate(unittest.TestCase):
 def test_verified_impact(self):self.assertEqual(evaluate(record())["bonus"],5)
 def test_independent_models(self):
  x=record();x["helper_ai"]="Claude";self.assertEqual(evaluate(x)["bonus"],0)
 def test_missing_benchmark(self):
  x=record();x["benchmark_products"]=[];self.assertEqual(evaluate(x)["reason"],"BENCHMARK_UNVERIFIED")
 def test_no_measurable_progress(self):
  x=record();x["after"]={"test_passed":4};self.assertEqual(evaluate(x)["bonus"],0)
 def test_failed_gate(self):
  x=record();x["quality_gate"]="FAIL";self.assertEqual(evaluate(x)["bonus"],0)
 def test_security_issue(self):
  x=record();x["critical_security_issues"]=True;self.assertEqual(evaluate(x)["bonus"],0)
 def test_partial_credit(self):
  x=record();x["core_objective_improved"]=False;self.assertEqual(evaluate(x)["bonus"],2)
 def test_missing_metrics(self):
  x=record();del x["baseline"];self.assertEqual(evaluate(x)["bonus"],0)
if __name__=="__main__":unittest.main()
