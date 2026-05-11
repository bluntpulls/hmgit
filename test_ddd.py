import a2
import unittest

class Test(unittest.TestCase):
    def test_add(self):
        result = a2.add(a=1, b=2)
        self.assertEqual(result, 3)

        def test_add2(self):
            result = a2.add(a=1, b=2)
            self.assertEqual(4, result)