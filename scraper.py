import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import NoSuchElementException, TimeoutException

class PinterestScraper:
    def __init__(self, keyword, max_images):
        self.keyword = keyword
        self.max_images = max_images
        self.image_urls = set()

    def start_browser(self):
        chrome_options = Options()
        chrome_options.add_argument("--incognito")
        # Ensure a human-like user-agent
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(10)

    def scrape(self):
        self.start_browser()
        search_url = f"https://id.pinterest.com/search/pins/?q={self.keyword}"
        self.driver.get(search_url)

        print(f"[*] Navigated to {search_url}")
        
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        
        while len(self.image_urls) < self.max_images:
            # Find image elements
            images = self.driver.find_elements(By.CSS_SELECTOR, "img[src*='pinimg.com']")
            
            for img in images:
                src = img.get_attribute("src")
                if src:
                    # Lewati format dinamis dan video
                    if src.lower().endswith((".gif", ".mp4", ".webp")):
                        continue

                    # Transform thumbnail URL to original size
                    # E.g. https://i.pinimg.com/236x/... -> https://i.pinimg.com/originals/...
                    if "/236x/" in src or "/564x/" in src or "/474x/" in src or "/736x/" in src:
                        original_src = src.replace("/236x/", "/originals/")\
                                          .replace("/564x/", "/originals/")\
                                          .replace("/474x/", "/originals/")\
                                          .replace("/736x/", "/originals/")
                        self.image_urls.add(original_src)
                        
                        if len(self.image_urls) >= self.max_images:
                            break

            print(f"[*] Collected {len(self.image_urls)} unique image URLs...")

            if len(self.image_urls) >= self.max_images:
                break
                
            # Scroll down to bottom to load more images
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            
            # Random "human-like" delay between 2-5 seconds
            time.sleep(random.uniform(2, 5))
            
            # Calculate new scroll height and compare with last scroll height
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                print("[*] Reached the end of the page or no new images loaded.")
                break
            last_height = new_height

        self.driver.quit()
        return list(self.image_urls)[:self.max_images]
