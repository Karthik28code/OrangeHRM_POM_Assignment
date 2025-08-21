# OrangeHRM Automation Assignment

## Website
OrangeHRM Demo: https://opensource-demo.orangehrmlive.com/web/index.php/auth/login  
Username: Admin  
Password: admin123  

## Workflows Automated (using Selenium + POM)
1. Login Flow
2. Navigate to PIM module
3. Add 3-4 Employees
4. Verify Employees in Employee List
5. Logout

## Project Structure
- utils/driver_setup.py : Driver initialization
- pages/login_page.py : Login page object
- pages/dashboard_page.py : Dashboard page object (PIM navigation + Logout)
- pages/pim_page.py : PIM page object (Add + Verify employees)
- tests/test_orangehrm.py : Main test script

## How to Run
1. Install dependencies: `pip install selenium pytest`
2. Ensure ChromeDriver is installed and in PATH
3. Run the test with: `pytest tests/test_orangehrm.py -s`
