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
