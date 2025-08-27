from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
service = Service(ChromeDriverManager().install())
class Navigation:
    def open_site(self):
        driver = webdriver.Chrome(service=service)
        driver.get("https://www.demoblaze.com/index.html")
        driver.implicitly_wait(10)
        return driver