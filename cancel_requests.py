from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ==========================================
# CONFIGURATION
# ==========================================

HTML_FILE = r"pending_follow_requests.html"

CHROME_BINARY = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CHROMEDRIVER = r"C:\Users\Kavinda\Downloads\InstagramAuto\chromedriver-win64\chromedriver-win64\chromedriver.exe"

PROFILE_PATH = r"C:\InstagramProfile"

# ==========================================
# EXTRACT USERNAMES FROM HTML
# ==========================================

print("Reading usernames...")

with open(HTML_FILE, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

usernames = []

tables = soup.find_all("table")

for table in tables:
    rows = table.find_all("tr")

    for row in rows:
        cells = row.find_all("td")

        if len(cells) == 2:
            label = cells[0].get_text(strip=True)

            if label == "Username":
                username = cells[1].get_text(strip=True)

                if username:
                    usernames.append(username)

usernames = list(dict.fromkeys(usernames))

print(f"Found {len(usernames)} usernames")

# ==========================================
# START CHROME
# ==========================================

options = Options()
options.binary_location = CHROME_BINARY

# Saves Instagram login session
options.add_argument(f"--user-data-dir={PROFILE_PATH}")

service = Service(CHROMEDRIVER)

driver = webdriver.Chrome(
    service=service,
    options=options
)

wait = WebDriverWait(driver, 10)

# ==========================================
# LOGIN
# ==========================================

driver.get("https://www.instagram.com")

input(
    "\nLogin if required.\n"
    "Once Instagram is fully loaded press ENTER...\n"
)

# ==========================================
# PROCESS ALL USERNAMES
# ==========================================

success = 0
failed = 0

for index, username in enumerate(usernames, start=1):

    print(f"\n[{index}/{len(usernames)}] {username}")

    try:

        driver.get(f"https://www.instagram.com/{username}/")

        time.sleep(3)

        # Find Requested button
        requested_buttons = driver.find_elements(
            By.XPATH,
            "//*[contains(text(),'Requested')]"
        )

        if not requested_buttons:
            print("No Requested button found")
            continue

        # Click Requested
        driver.execute_script(
            "arguments[0].click();",
            requested_buttons[0]
        )

        time.sleep(2)

        # Find Unfollow button in popup
        unfollow_buttons = driver.find_elements(
            By.XPATH,
            "//*[contains(text(),'Unfollow')]"
        )

        if not unfollow_buttons:
            print("Unfollow button not found")
            continue

        # Click Unfollow
        driver.execute_script(
            "arguments[0].click();",
            unfollow_buttons[0]
        )

        print("✓ Request cancelled")

        success += 1

        time.sleep(2)

    except Exception as e:

        failed += 1

        print("ERROR:", e)

print("\n===================================")
print(f"Completed")
print(f"Success: {success}")
print(f"Failed : {failed}")
print("===================================")

input("\nPress ENTER to close browser...")

driver.quit()