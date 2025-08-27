import time
from selenium.webdriver.common.by import By
class Mycart:
    def __init__(self, driver):
        self.driver = driver
    def place_order(self):
        time.sleep(2)
        self.driver.find_element(By.XPATH, value="//a[normalize-space()='Cart']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, value="//button[normalize-space()='Place Order']").click()
        self.driver.find_element(By.ID,value="name").send_keys("Saghira")
        self.driver.find_element(By.ID, value="country").send_keys("Pakistan")
        self.driver.find_element(By.ID,value="city").send_keys("Faislabad")
        self.driver.find_element(By.ID,value="card").send_keys("12345678900")
        self.driver.find_element(By.ID, value="month").send_keys("December")
        self.driver.find_element(By.ID, value="year").send_keys("2028")
        self.driver.find_element(By.XPATH, value="//button[normalize-space()='Purchase']").click()
        self.driver.find_element(By.XPATH, value="//button[normalize-space()='OK']").click()
        self.driver.get("https://www.demoblaze.com/index.html")
        time.sleep(2)