# Instagram Cancel Sent Request Script (Chrome)

Automatically cancel pending Instagram follow requests using Selenium and a data export file from Instagram.

## Features

* Extracts usernames from Instagram's exported **Pending Follow Requests** file.
* Opens each profile automatically.
* Detects accounts with a **Requested** status.
* Cancels the follow request by clicking **Requested → Unfollow**.
* Uses your existing Chrome profile to stay logged in.
* Works with Google Chrome and ChromeDriver.

---

## Requirements

* Python 3.12+ (recommended)
* Google Chrome
* ChromeDriver matching your Chrome version

Install dependencies:

```bash
pip install selenium beautifulsoup4
```
## ChromeDriver Setup

ChromeDriver **must match your installed Chrome version**.

### Check Your Chrome Version

1. Open Google Chrome.
2. Click **⋮ → Help → About Google Chrome**.
3. Note your version number.

Example:

```text
Version 149.0.7827.115 (Official Build) (64-bit)
```

### Download Matching ChromeDriver

Download the ChromeDriver version that matches your Chrome version from:

https://googlechromelabs.github.io/chrome-for-testing/

Example:

| Chrome Version | ChromeDriver Version |
| -------------- | -------------------- |
| 149.x.x.x      | 149.x.x.x            |
| 148.x.x.x      | 148.x.x.x            |
| 147.x.x.x      | 147.x.x.x            |

After downloading:

1. Extract the ZIP file.
2. Locate `chromedriver.exe`.
3. Update the script configuration:

```python
CHROMEDRIVER = r"C:\path\to\chromedriver.exe"
```

### Common Issues

#### ChromeDriver Version Mismatch

If you see errors such as:

```text
session not created
This version of ChromeDriver only supports Chrome version XXX
```

download the ChromeDriver version that matches your installed Chrome version.

#### Selenium Hangs on Startup

Some users running newer Python versions may experience issues with Selenium Manager. Using a manually downloaded ChromeDriver usually resolves the problem.

---

## Download Your Instagram Pending Requests File

### Step 1: Request Your Instagram Data

1. Open Instagram.
2. Go to **Settings and Privacy**.
3. Open **Accounts Center**.
4. Select **Your Information and Permissions**.
5. Click **Download Your Information**.
6. Choose **Download or Transfer Information**.
7. Select your Instagram account.
8. Choose **Some of your information**.
9. Under **Connections**, select:

```
Followers and Following
```

10. Request the download.
11. Wait for Instagram to generate the archive.

---

### Step 2: Extract the Archive

After downloading:

```text
instagram-username-yyyy-mm-dd/
└── connections/
    └── followers_and_following/
        └── pending_follow_requests.html
```

Copy:

```text
pending_follow_requests.html
```

into the same folder as the script.

---

## Configuration

Update these paths in the script:

```python
CHROME_BINARY = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CHROMEDRIVER = r"C:\path\to\chromedriver.exe"

PROFILE_PATH = r"C:\InstagramProfile"
```

---

## Usage

Run:

```bash
python cancel_requests.py
```

On the first run:

1. Log into Instagram.
2. Press ENTER in the terminal.

The script will:

1. Read usernames from `pending_follow_requests.html`
2. Visit each profile
3. Click `Requested`
4. Click `Unfollow`
5. Continue until all requests are processed

---

## Disclaimer

This project is for educational and personal-use purposes only.

Instagram may change its interface at any time, which can require updates to the selectors used by the script.

Use responsibly and at your own risk.
