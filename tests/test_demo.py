import unittest
from demo.server import decide
class TestMock(unittest.TestCase):
    def test_click(self): self.assertEqual(decide({'command':'click blue','colors':['blue']}),{'action':'click','color':'blue'})
    def test_missing(self): self.assertEqual(decide({'command':'click blue','colors':['red']}),{'action':'wait'})
    def test_unspecified(self): self.assertEqual(decide({'command':'hello','colors':['blue']}),{'action':'wait'})
if __name__=='__main__':unittest.main()
