import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

# -------- SETTINGS --------
SEARCH_TERM = "cats"
SAVE_FOLDER = "downloaded_images"
SCROLL_TIMES = 3

# -------- CREATE FOLDER --------
os.makedirs(SAVE_FOLDER, exist_ok=True)

# -------- START BROWSER --------
driver = webdriver.Chrome()
driver.get(f"https://imgur.com/search?q={SEARCH_TERM}")

time.sleep(3)

# -------- SCROLL TO LOAD IMAGES --------
for _ in range(SCROLL_TIMES):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

# -------- FIND IMAGE ELEMENTS --------
images = driver.find_elements(By.TAG_NAME, "img")

print(f"Found {len(images)} images")

# -------- DOWNLOAD IMAGES --------
count = 0

for img in images:
    src = img.get_attribute("src")

    if src and src.startswith("http"):
        try:
            image_data = requests.get(src, timeout=10).content
            file_path = os.path.join(SAVE_FOLDER, f"image_{count}.jpg")

            with open(file_path, "wb") as f:
                f.write(image_data)

            count += 1
            print(f"Downloaded image {count}")

        except Exception as e:
            print("Failed:", e)

driver.quit()
print("Done!")
