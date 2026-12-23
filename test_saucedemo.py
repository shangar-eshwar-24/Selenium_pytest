import time
import openpyxl
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

workbook = openpyxl.load_workbook("test.xlsx")

login_sheet = workbook["Login"]
login_data = []

for row in range(2, login_sheet.max_row+1):
    uname = login_sheet.cell(row, 1).value
    pwd = login_sheet.cell(row, 2).value
    login_data.append((uname, pwd))

cust_sheet = workbook["Customer"]
cust_data = []
print(len(cust_data))
for row in range(2, cust_sheet.max_row+1):
    fname = cust_sheet.cell(row, 1).value
    lname = cust_sheet.cell(row, 2).value
    pcode = cust_sheet.cell(row, 3).value
    cust_data.append((fname, lname, pcode))
workbook.close()    

class sauce_demo:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def log_in(self, u_name, password):
        uname = self.driver.find_element(By.ID, "user-name")
        uname.send_keys(u_name)
        time.sleep(1)
        # pwd = self.driver.find_element(By.NAME, "password")
        self.wait.until(EC.presence_of_element_located((By.ID, "password"))).send_keys(password)
        time.sleep(1)
        sub = self.driver.find_element(By.ID, "login-button")
        sub.click()
        if "inventory" in self.driver.current_url:
            print(u_name, ": Login Successfull!!!")
            return True
        else:
            error = self.driver.find_element(By.XPATH, '//*[@id="login_button_container"]/div/form/div[3]/h3').text
            print(u_name, error)
            return False

    def add_to_cart(self):
        time.sleep(1)
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        time.sleep(1)
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()

    def open_cart(self):
        self.driver.find_element(By.ID, "shopping_cart_container").click()
        assert "cart" in self.driver.current_url
        print("Cart has been saved")
        # print("OPEN_CART\n")

    def check_out(self):
        time.sleep(2)
        # print("BEFORE: CHECK_OUT")
        self.driver.find_element(By.XPATH, "//*[@id='checkout']").click()
        assert "checkout" in self.driver.current_url
        print("Customer Details")

    def cust_details(self, fname, lname, pcode):
        # print("Customer Details\n")
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys(fname)
        time.sleep(1)
        self.driver.find_element(By.ID, "last-name").send_keys(lname)
        time.sleep(1)
        self.driver.find_element(By.ID, "postal-code").send_keys(pcode)
        time.sleep(1)
        self.driver.find_element(By.ID, "continue").click()
        if "step-two" in self.driver.current_url:
            print(fname, lname, ": Checkout Overview")
            return True
        else:
            error = self.driver.find_element(By.XPATH, '//*[@id="checkout_info_container"]/div/form/div[1]/div[4]').text
            print(fname, error)
            return False

    def finish(self):
        time.sleep(1)
        # print("Finish!!!\n")
        self.driver.find_element(By.ID, "finish").click()
        suc_message = self.driver.find_element(By.CLASS_NAME, "complete-header").text
        print("Success Message:", suc_message)
        if suc_message == "Thank you for your order!":
            print("Finished Successfully...")
            return True
        else:
            print("Page Locked")
            return False

    def back_home(self):
        time.sleep(1)
        # print("Back Home !!!\n")
        self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "btn_small"))).click()

    def log_out(self):
        time.sleep(1)
        self.wait.until(EC.visibility_of_element_located((By.ID, "react-burger-menu-btn"))).click()
        time.sleep(1)
        self.driver.find_element(By.ID, "logout_sidebar_link").click()
        assert "https://www.saucedemo.com/" == self.driver.current_url
        print("Logged Out Successfully...")

@pytest.mark.parametrize("row", range(len(cust_data)))
def test_login(row):
    driver = webdriver.Edge()

    try:             
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()
        wait = WebDriverWait(driver, 10)
        
        obj = sauce_demo(driver, wait)
        login = obj.log_in(login_data[row][0], login_data[row][1])
        if login == False:
            driver.get("https://www.saucedemo.com/")
        obj.add_to_cart()
        obj.open_cart()
        obj.check_out()
        cust_status = obj.cust_details(cust_data[row][0], cust_data[row][1], cust_data[row][2])
        if cust_status == False:
            print()
            driver.get("https://www.saucedemo.com/")
        fin_status = obj.finish()
        if fin_status == False:
            print()
            driver.get("https://www.saucedemo.com/")
        obj.back_home()
        obj.log_out()
        print()
    # except Exception as e:
    #     print("Error:",e)
    finally:
        driver.quit()
