import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
class Login:
    def __init__(self,driver):
        self.driver = driver
    def login_page(self):
        self.driver.find_element(By.ID,value="login2").click()
        time.sleep(2)
        self.driver.find_element(By.ID, value="loginusername").send_keys("Najam")
        self.driver.find_element(By.ID, value="loginpassword").send_keys("Abc@123")
        self.driver.find_element(By.XPATH,value="//button[normalize-space()='Log in']").click()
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

