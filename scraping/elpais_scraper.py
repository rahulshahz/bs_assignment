from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from config.config import ELPAIS_OPINION_URL
from utils.file_utils import save_image
import time

def accept_cookies(browser):
    selectors = [
        "//button[contains(text(), 'Acepto')]",
        "//button[@id='didomi-notice-agree-button']"
    ]
    for selector in selectors:
        try:
            btn = browser.find_element(By.XPATH, selector)
            if btn.is_displayed():
                btn.click()
                time.sleep(1)
                return
        except NoSuchElementException:
            continue

def get_article_urls(browser):
    browser.get(ELPAIS_OPINION_URL)
    try:
        WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.TAG_NAME, "article")))
    except TimeoutException:
        return []
    
    accept_cookies(browser)
    time.sleep(1)
    
    articles = browser.find_elements(By.CSS_SELECTOR, "article h2 a")
    urls = []
    for article in articles:
        href = article.get_attribute("href")
        if href and "/opinion/" in href and href not in urls:
            urls.append(href)
        if len(urls) >= 5:
            break
    return urls

def open_tabs(browser, urls):
    tabs = []
    for i, url in enumerate(urls):
        if i == 0:
            browser.get(url)
            tabs.append(browser.current_window_handle)
        else:
            browser.execute_script("window.open('');")
            browser.switch_to.window(browser.window_handles[-1])
            browser.get(url)
            tabs.append(browser.current_window_handle)
    time.sleep(2)
    return tabs

def extract_content(browser, url, tab_num):
    accept_cookies(browser)
    
    try:
        WebDriverWait(browser, 5).until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        browser.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
    except TimeoutException:
        pass
    
    # Get title
    try:
        title = browser.find_element(By.CSS_SELECTOR, "h1").text.strip()
    except:
        try:
            title = browser.title.split(" | ")[0].strip()
        except:
            return None
    
    if not title:
        return None
    
    # Get content
    try:
        paragraphs = browser.find_elements(By.CSS_SELECTOR, ".a_c p")
        content = " ".join([p.text.strip() for p in paragraphs if p.text.strip()])
        if not content:
            content = "Content not available"
    except:
        content = "Content not available"
    
    # Get and save image
    image_url = None
    image_path = None
    try:
        img = browser.find_element(By.CSS_SELECTOR, "figure img")
        img_src = img.get_attribute("src") or img.get_attribute("data-src")
        if img_src and "http" in img_src:
            image_url = img_src
            image_filename = f"article_{tab_num}.jpg"
            image_path = f"images/articles/{image_filename}"
            save_image(img_src, image_path)
    except:
        pass
    
    return {
        "title": title, 
        "content": content, 
        "url": url,
        "image_url": image_url,
        "image_path": image_path
    }

def cleanup_tabs(browser, tabs, original):
    try:
        for tab in tabs[1:]:
            browser.switch_to.window(tab)
            browser.close()
        browser.switch_to.window(original)
    except:
        pass

def fetch_articles(browser):
    print("   📄 Getting article links...")
    urls = get_article_urls(browser)
    if not urls:
        return []
    
    print(f"   🗂️ Opening {len(urls)} tabs...")
    original = browser.current_window_handle
    tabs = open_tabs(browser, urls)
    
    print("   📖 Reading articles...")
    results = []
    for i, (url, tab) in enumerate(zip(urls, tabs)):
        browser.switch_to.window(tab)
        content = extract_content(browser, url, i+1)
        if content:
            results.append(content)
    
    cleanup_tabs(browser, tabs, original)
    print(f"   ✅ Scraped {len(results)} articles!")
    return results