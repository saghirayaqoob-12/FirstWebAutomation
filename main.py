from Add_product import Product
from Login import Login
from Open_browser import Navigation
from Signup import Signup
from mycart import Mycart
# open site
nav = Navigation()
driver = nav.open_site()
#signup user
#signup=Signup(driver)
#signup.signup_page()
#login functionality
#login=Login(driver)
#login.login_page()
# select product
product = Product(driver)
product.add_product()
#open cart and confirm order
cart = Mycart(driver)
cart.place_order()
#input("Press ENTER to close browser...")
driver.quit()