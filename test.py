from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

driver_path = r"C:\Users\Kavinda\Downloads\InstagramAuto\chromedriver-win64\chromedriver-win64\chromedriver.exe"

options = Options()
options.binary_location = chrome_path

service = Service(driver_path)

driver = webdriver.Chrome(
    service=service,
    options=options
)

driver.get("https://www.google.com")

print("Chrome started successfully!")

input("Press Enter to close...")
driver.quit()