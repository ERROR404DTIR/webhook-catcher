import unittest
from main import safe_headers,make_record
class WebhookTests(unittest.TestCase):
 def test_secret_headers_are_redacted(self):
  h=safe_headers({"Authorization":"Bearer secret","Content-Type":"application/json","Cookie":"sid=x"})
  self.assertEqual(h["Authorization"],"[REDACTED]")
  self.assertEqual(h["Cookie"],"[REDACTED]")
  self.assertEqual(h["Content-Type"],"application/json")
 def test_record_keeps_body_unless_disabled(self):
  r=make_record("POST","/hook",{"X-Test":"yes"},b'{"ok":true}')
  self.assertEqual(r["body"],'{"ok":true}')
  self.assertIsNone(make_record("POST","/",{},b"secret",True)["body"])
 def test_body_is_bounded(self):
  r=make_record("POST","/",{},b"x"*(1024*1024+5))
  self.assertTrue(r["body_truncated"])
  self.assertEqual(len(r["body"]),1024*1024)
if __name__=="__main__": unittest.main()
