from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import requests
import time

# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------
URL = "https://www.lids.com/mlb-los-angeles-dodgers/-los-angeles-dodgers-new-era-2025-world-series-champions-59fifty-fitted-hat-black/o-3487+t-14444311+p-9100251606041+z-9-685796307"
TARGET_SIZE = "7 1/2"
CHECK_INTERVAL = 300  # seconds
DISCORD_WEBHOOK = ""

# ---------------------------------------------------------
# Helper functions
# ---------------------------------------------------------
def notify_discord(message):
    """Send a message to Discord webhook."""
    payload = {"content": message, "username": "Lids Monitor"}
    try:
        requests.post(DISCORD_WEBHOOK, json=payload, timeout=10)
    except Exception as e:
        print("Discord send error:", e)

def setup_browser():
    """Configure Chrome for headless Docker operation."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--log-level=3") 
    return webdriver.Chrome(options=options)

def check_stock():
    """Load the Lids page and check for target size availability."""
    driver = setup_browser()
    driver.get(URL)
    time.sleep(5)

    elements = driver.find_elements(By.CSS_SELECTOR, "label.radio.size-selector-button")
    if not elements:
        print("No size labels found.")
        driver.quit()
        return False

    found = False
    for el in elements:
        label_text = el.get_attribute("aria-label") or el.text
        if TARGET_SIZE in label_text:
            classes = el.get_attribute("class")
            if "unavailable" not in classes:
                found = True
            print(f"Found {label_text}: {'In Stock' if found else 'Out of Stock'}")
            break

    driver.quit()
    return found

# ---------------------------------------------------------
# Main loop
# ---------------------------------------------------------
if __name__ == "__main__":
    notify_discord("🚀 Lids monitor container has started successfully.")
    print(f"Monitoring {TARGET_SIZE} every {CHECK_INTERVAL} seconds...")

    while True:
        try:
            if check_stock():
                msg = f"✅ **{TARGET_SIZE} is IN STOCK!**\n{URL}"
                notify_discord(msg)
                print(msg)
            else:
                print(f"{TARGET_SIZE} not in stock yet...")
        except Exception as e:
            print("Error:", e)
        time.sleep(CHECK_INTERVAL)