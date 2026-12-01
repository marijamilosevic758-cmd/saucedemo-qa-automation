import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    options=webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")
    driver=webdriver.Chrome(options=options)
    driver.get("https://saucedemo.com")
    yield driver
    driver.quit()
    
def test_successful_login(driver):
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By. ID, "password").send_keys("secret_sauce")
    driver.find_element(By. ID, "login-button").click()
    
    assert "inventory.html" in driver.current_url
    title=driver.find_element(By.CLASS_NAME, "title").text
    assert title== "Products"
    
def test_invalid_login_error_message(driver):
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()
    
    error_element = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "Username and password do not match" in error_element.text
    
def test_add_item_to_cart(driver):
    driver.find_element(By.ID, "user-name").send_keys ("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert cart_badge =="1"
    
    
def test_complete_checkout_flow(driver):
      driver.find_element(By.ID, "user-name").send_keys ("standard_user")
      driver.find_element(By.ID, "password").send_keys("secret_sauce")
      driver.find_element(By.ID, "login-button").click()
        
      driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
      driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    
      WebDriverWait(driver, 5).until(
          EC.element_to_be_clickable((By.ID, "checkout"))
      ).click()
      
      driver.find_element(By.ID, "first-name").send_keys("Milos")
      driver.find_element(By.ID, "last-name").send_keys("Petrovic")
      driver.find_element(By.ID, "postal-code").send_keys("11000")
      driver.find_element(By.ID, "continue").click()
      
      driver.find_element(By.ID, "finish").click()
      
      confirmation_header = WebDriverWait(driver, 5).until(
          EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
      )
      assert confirmation_header.text == "Thank you for your order!"
          
            
    