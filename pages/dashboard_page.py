from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.pim_tab = (By.XPATH, "//span[text()='PIM']")
        self.profile_dropdown = (By.CLASS_NAME, "oxd-userdropdown-tab")
        self.logout_btn = (By.XPATH, "//a[text()='Logout']")

    def go_to_pim(self):
        ActionChains(self.driver).move_to_element(
            self.driver.find_element(*self.pim_tab)
        ).click().perform()

    def logout(self):
        self.driver.find_element(*self.profile_dropdown).click()
        self.driver.find_element(*self.logout_btn).click()
