from selenium import webdriver

def get_driver():
    driver = webdriver.Chrome()   # Ensure chromedriver is in PATH
    driver.maximize_window()
    driver.implicitly_wait(10)
    return driver
