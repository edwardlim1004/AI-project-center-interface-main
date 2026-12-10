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
        text=make_message(example(),"edwardlim1004@gmail.com","edwardlim1004@gmail.com").get_body(preferencelist=("plain",)).get_content()
        self.assertIn("결재 요청",text)
        self.assertIn("링크 클릭",text)
    def test_html_approval_panel_is_navigation_only(self):
        msg=make_message(example(),"edwardlim1004@gmail.com","edwardlim1004@gmail.com")
        self.assertTrue(msg.is_multipart())
        html=msg.get_body(preferencelist=("html",)).get_content()
        self.assertIn("프로젝트 결재 화면 열기",html)
        self.assertIn("/hq approve AUCTION-053",html)
        self.assertIn("버튼 클릭만으로 승인되지 않습니다",html)
        self.assertIn(example()["approval_url"],html)
    def test_html_escapes_untrusted_title(self):
        d=example();d["title"]="<script>alert(1)</script>"
        msg=make_message(d,"edwardlim1004@gmail.com","edwardlim1004@gmail.com")
        html=msg.get_body(preferencelist=("html",)).get_content()
        self.assertNotIn("<script>",html)
        self.assertIn("&lt;script&gt;",html)

if __name__=="__main__":unittest.main()
