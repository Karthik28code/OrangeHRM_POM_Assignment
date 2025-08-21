from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PimPage

def test_orangehrm_workflow():
    driver = get_driver()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Step 1: Login
    login = LoginPage(driver)
    login.login("Admin", "admin123")

    # Step 2: Navigate to PIM
    dashboard = DashboardPage(driver)
    dashboard.go_to_pim()

    # Step 3 & 4: Add + Verify Employees (with duplicate ID handling)
    pim = PimPage(driver)
    employees = [("Abdul", "Kalam"), ("Bhagat", "Singh"), ("Velu", "Nachiyar"), ("NSC", "Bose")]
    for fname, lname in employees:
        pim.add_and_verify_employee(fname, lname)

    # Step 5: Logout
    dashboard.logout()
    driver.quit()
