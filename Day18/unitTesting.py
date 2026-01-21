import unittest
# = is called reference generator and assignment operator
# in function name we should add "test" in the name example- test_prince or testprince
def sqr(x):
    return x+x               
class MyTestClass(unittest.TestCase):
    def test_sqr1(self):
        ans=sqr(2)
        self.assertEqual(ans,4)
    def test_sqr2(self):
        ans=sqr(3)
        self.assertEqual(ans,9)
    def test_sqrFun(self):
        ans=sqr(4)
        self.assertEqual(ans,16)
        
unittest.main()

import unittest
class MyTestClass(unittest.TestCase):
    def setUp(self):
        print("SetUp method executed...")
    def test_(self):
        print("Test1 method executed...")
    def tearDown(self):
        print("tearDown Method executed...")
unittest.main()

import unittest
class MyTestClass(unittest.TestCase):
    def setUp(self):       # work as a constructor
        print("SetUp method executed...")
    def test_1(self):
        print("Test1 method executed...")
    def test_2(self):
        print("Test2 method executed...")
    def tearDown(self):     # work as a destructor
        print("tearDown Method executed...")
unittest.main()


'''Types of methods
1. Instance method(self)
2. static method @staticmethod
3. class method  @classmethod
'''
import unittest
class MyTestClass(unittest.TestCase):
    def setUp(self):       # work as a constructor
        print("SetUp method executed...")
    def test_1(self):
        print("Test1 method executed...")
    def tearDown(self):     # work as a destructor
        print("tearDown Method executed...")
    @classmethod
    def setUpClass(cls):
        print("setUpClass method executed...")
    @classmethod
    def tearDownClass(cls):
        print("tearDownClass method executed...")
unittest.main()

import unittest
class MyTestClass(unittest.TestCase):
    def setUp(self):       # work as a constructor
        print("SetUp method executed...")
    def test_1(self):
        print("Test1 method executed...")
    def test_2(self):
        print("Test2 method executed...")
    def tearDown(self):     # work as a destructor
        print("tearDown Method executed...")
    @classmethod
    def setUpClass(cls):
        print("setUpClass method executed...")
    @classmethod
    def tearDownClass(cls):
        print("tearDownClass method executed...")
unittest.main()

