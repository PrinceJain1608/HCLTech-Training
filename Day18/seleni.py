import selenium.webdriver as web
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver = web.Chrome()
time.sleep(1)
driver.get("http://google.co.in")
time.sleep(1)
searchBox=driver.find_element(By.NAME,'q')
searchBox.send_keys("JECRC")
time.sleep(1)
searchBox.send_keys(Keys.ENTER)
time.sleep(5)
driver.quit()

from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(5)
