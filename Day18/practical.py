import unittest
import selenium.webdriver as web
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
driver=None
class MyTestClass(unittest.TestCase):
  @classmethod
  def setUpClass(cls):
    global driver
    driver=web.Chrome()
    driver.maximize_window()
    driver.get("https://practicetestautomation.com/practice-test-login/")
  def test_login(self):
    time.sleep(2)
  @classmethod
  def tearDownClass(cls):
    global driver
    driver.quit()
unittest.main()

import unittest
import selenium.webdriver as web
from selenium.webdriver.common.by import By
import time

driver = None

class MyTestClass(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        global driver
        driver = web.Chrome()
        driver.maximize_window()
        driver.get("https://practicetestautomation.com/practice-test-login/")

    def test_login_and_logout(self):
        time.sleep(2)

        # ---------- LOGIN ----------
        driver.find_element(By.ID, "username").send_keys("student")
        driver.find_element(By.ID, "password").send_keys("Password123")
        driver.find_element(By.ID, "submit").click()

        time.sleep(2)

        # Verify login success
        success_text = driver.find_element(By.TAG_NAME, "h1").text
        self.assertEqual(success_text, "Logged In Successfully")

        # ---------- LOGOUT ----------
        driver.find_element(By.LINK_TEXT, "Log out").click()
        time.sleep(2)

        # Verify logout (login button visible again)
        login_btn = driver.find_element(By.ID, "submit")
        self.assertTrue(login_btn.is_displayed())

    @classmethod
    def tearDownClass(cls):
        global driver
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    unittest.main()


import unittest
import selenium.webdriver as web
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver = None
class MyTestClass(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global driver
        driver = web.Chrome()
        driver.maximize_window()
        driver.get("https://practicetestautomation.com/practice-test-login/")

    def test_login(self):
        global driver
        username = driver.find_element(By.NAME, 'username')
        username.send_keys("student")

        password = driver.find_element(By.NAME, 'password')
        password.send_keys("Password123")

        submit = driver.find_element(By.ID, 'submit')
        submit.click()
        
        time.sleep(7)

    def test_logout(self):
        global driver
        log_out = driver.find_element(By.CLASS_NAME, "wp-block-button__link")
        log_out.click()
        time.sleep(5)

    @classmethod
    def tearDownClass(cls):
        global driver
        driver.quit()

unittest.main()
