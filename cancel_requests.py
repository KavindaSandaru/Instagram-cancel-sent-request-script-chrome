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

# Remove duplicates while preserving order
usernames = list(dict.fromkeys(usernames))

print(f"Found {len(usernames)} usernames")

# ==========================================
# START CHROME
# ==========================================

options = Options()
options.binary_location = CHROME_BINARY

# Reuse Instagram login session
options.add_argument(f"--user-data-dir={PROFILE_PATH}")

service = Service(CHROMEDRIVER)

driver = webdriver.Chrome(
    service=service,
    options=options
)

wait = WebDriverWait(driver, 15)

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
skipped = 0

for index, username in enumerate(usernames, start=1):

    print(f"\n[{index}/{len(usernames)}] Processing: {username}")

    try:

        profile_url = f"https://www.instagram.com/{username}/"

        driver.get(profile_url)

        # Wait for page load
        time.sleep(3)

        # ==========================================
        # FIND REQUESTED BUTTON
        # ==========================================

        requested_buttons = driver.find_elements(
            By.XPATH,
            "//button[contains(., 'Requested')]"
        )

        if not requested_buttons:
            print("No Requested button found. Skipping.")
            skipped += 1
            continue

        requested_btn = requested_buttons[0]

        # Scroll into view
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            requested_btn
        )

        time.sleep(1)

        # Click Requested button
        driver.execute_script(
            "arguments[0].click();",
            requested_btn
        )

        print("Clicked Requested")

        # ==========================================
        # CLICK UNFOLLOW IN POPUP
        # ==========================================

        unfollow_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Unfollow')]")
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            unfollow_btn
        )

        print("Clicked Unfollow")

        # ==========================================
        # VERIFY REQUEST WAS CANCELLED
        # ==========================================

        time.sleep(3)

        driver.refresh()

        time.sleep(3)

        follow_buttons = driver.find_elements(
            By.XPATH,
            "//button[contains(., 'Follow')]"
        )

        requested_buttons = driver.find_elements(
            By.XPATH,
            "//button[contains(., 'Requested')]"
        )

        if follow_buttons and not requested_buttons:
            print("✓ Request successfully cancelled")
            success += 1
        else:
            print("✗ Cancellation could not be verified")
            failed += 1

        # Small delay to avoid rate limits
        time.sleep(2)

    except Exception as e:

        failed += 1

        print(f"ERROR: {e}")

        try:
            driver.save_screenshot(
                f"error_{username}.png"
            )
        except:
            pass

# ==========================================
# SUMMARY
# ==========================================

print("\n===================================")
print("COMPLETED")
print(f"Success : {success}")
print(f"Failed  : {failed}")
print(f"Skipped : {skipped}")
print("===================================")

input("\nPress ENTER to close browser...")

driver.quit()
