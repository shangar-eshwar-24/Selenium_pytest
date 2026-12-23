import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

workbook = openpyxl.load_workbook("test.xlsx")
login_sheet = workbook["Login"]
login_data = []
print(login_sheet)

for row in range(2, login_sheet.max_row+1):
    uname = login_sheet.cell(row, 1).value
    pwd = login_sheet.cell(row, 2).value
    login_data.append((uname, pwd))

cust_sheet = workbook["Customer"]
cust_data = []
for row in range(2, cust_sheet.max_row+1):
    fname = cust_sheet.cell(row, 1).value
    lname = cust_sheet.cell(row, 2).value
    pcode = cust_sheet.cell(row, 3).value
    cust_data.append((fname, lname, pcode))

print(login_data)
print()
workbook.close()
print(cust_data)
