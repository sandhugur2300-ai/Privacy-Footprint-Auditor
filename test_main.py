from main import audit
import unittest
class TestAudit(unittest.TestCase):
 def test_email(self): self.assertEqual(audit('hello test@example.org')['email'],1)
 def test_empty(self): self.assertEqual(sum(audit('hello').values()),0)
if __name__=='__main__': unittest.main()
