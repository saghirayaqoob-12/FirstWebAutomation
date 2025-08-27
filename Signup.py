import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
class Signup:
    def __init__(self,driver):
        self.driver = driver
    def signup_page(self):
        self.driver.find_element(By.XPATH,value="//a[@id='signin2']").click()
        time.sleep(2)
        self.driver.find_element(By.ID, value="sign-username").send_keys("Najam")
        self.driver.find_element(By.ID, value="sign-password").send_keys("Abc@123")
        self.driver.find_element(By.XPATH,value="//button[normalize-space()='Sign up']").click()
        time.sleep(2)
        try:
            alert = self.driver.switch_to.alert
            print("Alert says:", alert.text)
            alert.accept()
            time.sleep(2)
        except:
            print("No alert appeared after signup.")
        self.driver.get("https://www.demoblaze.com/index.html")
        time.sleep(2)

