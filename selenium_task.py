from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def saucedemo_automation():
    # Launch browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    # Open website
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)

    # Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # Fetch title & URL
    print("title:", driver.title)
    print("current URL:", driver.current_url)

    # Save entire webpage content
    page_content = driver.page_source
    with open("webpage_task_11.txt", "w", encoding="utf-8") as file:
        file.write(page_content)

    driver.quit()

saucedemo_automation()
