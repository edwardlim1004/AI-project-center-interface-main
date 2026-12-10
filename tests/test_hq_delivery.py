import unittest
from scripts.validate_delivery import validate
from scripts.send_delivery_mail import make_message

def example():
    return {
      "task_id":"AUCTION-053","title":"Review sample","author_ai":"Claude","reviewer_ai":"Gemini",
      "result_url":"https://drive.google.com/drive/folders/1MTjKlUXF3c3xpxGiGoeJcPoSoVywaNUa",
      "pull_request_url":"https://github.com/edwardlim1004/realestate_AI_anysis_20260927/pull/53",
      "ci_url":"https://github.com/edwardlim1004/realestate_AI_anysis_20260927/actions/runs/1234",
      "approval_url":"https://github.com/edwardlim1004/realestate_AI_anysis_20260927/pull/53",
      "commit_sha":"a"*40,"review_status":"REVIEW_PASSED","summary":"Validated research","limitations":"Live API pending"
    }

class TestDelivery(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate(example())["task_id"],"AUCTION-053")
    def test_independent_review(self):
        d=example();d["reviewer_ai"]=d["author_ai"]
        with self.assertRaises(ValueError): validate(d)
    def test_no_untrusted_links(self):
        d=example();d["approval_url"]="https://example.com/"
        with self.assertRaises(ValueError):validate(d)
    def test_reject_query(self):
        d=example();d["result_url"]+="?api_key=xyz"
        with self.assertRaises(ValueError):validate(d)
    def test_email_no_auto_approve(self):
        text=make_message(example(),"edwardlim1004@gmail.com","edwardlim1004@gmail.com").get_content()
        self.assertIn("결재 요청",text)
        self.assertIn("링크 클릭",text)

if __name__=="__main__":unittest.main()
