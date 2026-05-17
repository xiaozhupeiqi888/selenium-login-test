from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest
import time
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Firefox()
        self.driver.get('http://127.0.0.1:5000/login')
        time.sleep(2)
    def tearDown(self):
        self.driver.quit()
    def test_1(self):
        driver = self.driver
        driver.find_element(By.ID,'username').clear()
        driver.find_element(By.ID,'username').send_keys('test')
        driver.find_element(By.ID,'password').clear()
        driver.find_element(By.ID,'password').send_keys('a11111')
        driver.find_element(By.ID,'login_submit').click()
        driver.implicitly_wait(3)
        self.assertIn('登陆成功',driver.page_source)
    def test_2(self):
        driver = self.driver
        driver.find_element(By.ID, 'username').clear()
        driver.find_element(By.ID, 'username').send_keys('test')
        driver.find_element(By.ID, 'password').clear()
        driver.find_element(By.ID, 'password').send_keys('a111')
        driver.find_element(By.ID, 'login_submit').click()
        WebDriverWait(driver, 3,0.5).until(ec.presence_of_element_located((By.ID,'error')))
        self.assertEqual('账号密码错误',driver.find_element(By.ID,'error').text)

if __name__ == '__main__':
    unittest.main()