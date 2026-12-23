# Selenium + Pytest Automation (SauceDemo)

End-to-end automated testing for [SauceDemo](https://www.saucedemo.com/) using **Selenium WebDriver (Edge)**, **Pytest**, and **Excel (`openpyxl`)** for data-driven testing.

## Features

- **Data-Driven Testing:** Reads login credentials and customer checkout details dynamically from `test.xlsx`.
- **Parameterized Execution:** Runs the full test flow for each data row using `@pytest.mark.parametrize`.
- **End-to-End Flow Coverage:**
  1. Log in with credentials from the `Login` sheet.
  2. Add items (`Sauce Labs Backpack` and `Sauce Labs Bike Light`) to the cart.
  3. Open the cart and proceed to checkout.
  4. Fill in customer details from the `Customer` sheet.
  5. Complete the order and verify the confirmation message (`Thank you for your order!`).
  6. Navigate back home and log out.
- **Explicit Waits:** Uses `WebDriverWait` and `expected_conditions` for reliable element interaction.

## Prerequisites

- Python 3.x
- Microsoft Edge browser (with compatible Edge WebDriver)
- Required Python packages:
  ```bash
  pip install selenium pytest openpyxl
