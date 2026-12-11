import unittest
from pathlib import Path
HTML=Path("hq/continuity/index.html").read_text(encoding="utf-8")
class TestHQ(unittest.TestCase):
 def test_continuity(self):
  for x in ("업무 승계 의사결정","인수인계 기록 생성","SIMULATION_ONLY","Edward 승인 필요","github.com/edwardlim1004"):
   self.assertIn(x,HTML)
 def test_cross_review(self):
  for x in ("교차검증 → 개선 학습 루프","rev-reviewer","rev-evidence","source:\"MANUAL_DEMO_EVENT\"","min_independent_reviews:5","교차검증 공유 JSON 저장"):
   self.assertIn(x,HTML)
 def test_no_fake_performance(self):
  self.assertIn("실측 검토 이벤트 없음",HTML)
  self.assertIn("N/A",HTML)
 def test_no_mutation(self):
  self.assertNotIn("Authorization:",HTML)
  self.assertNotIn("localStorage",HTML)
 def test_mobile(self):
  self.assertIn("@media(max-width:800px)",HTML)
if __name__=="__main__":unittest.main()
