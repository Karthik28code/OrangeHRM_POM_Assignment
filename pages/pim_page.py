from selenium.webdriver.common.by import By
import time


class PimPage:
    def __init__(self, driver):
        self.driver = driver
        self.add_employee_btn = (By.LINK_TEXT, "Add Employee")
        self.first_name = (By.NAME, "firstName")
        self.last_name = (By.NAME, "lastName")
        self.emp_id = (By.XPATH, "//label[text()='Employee Id']/../following-sibling::div/input")
        self.save_btn = (By.XPATH, "//button[@type='submit']")
        self.employee_list = (By.LINK_TEXT, "Employee List")
        self.search_emp_id = (By.XPATH, "//label[text()='Employee Id']/../following-sibling::div/input")
        self.search_btn = (By.XPATH, "//button[@type='submit']")
        self.error_box = (By.XPATH, "//span[contains(text(),'already exists')]")

    def add_and_verify_employee(self, fname, lname):
        """Add employee by name.
        If Employee ID already exists error, search employee by ID."""

        # Click Add Employee
        self.driver.find_element(*self.add_employee_btn).click()

        # Fill employee details
        self.driver.find_element(*self.first_name).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)

        # Capture auto-generated Employee ID
        emp_id_value = self.driver.find_element(*self.emp_id).get_attribute("value")

        # Save employee
        self.driver.find_element(*self.save_btn).click()
        time.sleep(2)

        # Check if error occurred
        try:
            error = self.driver.find_element(*self.error_box).text
            if "already exists" in error:
                print(f"Employee ID {emp_id_value} already exists. Searching instead...")

                # Navigate to Employee List
                self.driver.find_element(*self.employee_list).click()
                time.sleep(1)

                # Search by Employee ID
                self.driver.find_element(*self.search_emp_id).send_keys(emp_id_value)
                self.driver.find_element(*self.search_btn).click()
                time.sleep(2)

                page_src = self.driver.page_source
                assert emp_id_value in page_src, f"Employee ID {emp_id_value} not found!"
                print(f"Employee with ID {emp_id_value} already exists and verified in list.")
                return
        except:
            pass  # No error means employee added successfully

        # Normal verification by name
        self.driver.find_element(*self.employee_list).click()
        time.sleep(1)
        self.driver.find_element(*self.search_emp_id).send_keys(emp_id_value)
        self.driver.find_element(*self.search_btn).click()
        time.sleep(2)

        page_src = self.driver.page_source
        assert emp_id_value in page_src, f"Employee ID {emp_id_value} not found after adding!"
        print(f"Employee {fname} {lname} added with ID {emp_id_value} and verified.")
