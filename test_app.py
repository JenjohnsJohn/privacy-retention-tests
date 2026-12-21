import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.decision(30,30,False) == "review")
        self.assertTrue(app.decision(29,30,False) == "retain")
        self.assertTrue(app.decision(31,30,True) == "hold")
        self.assertTrue(app.decision(31,None,False) == "missing expiry")
