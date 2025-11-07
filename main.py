import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from concurrent.futures import ThreadPoolExecutor, as_completed
from core.driver_local import get_local_driver
from core.driver_browserstack import get_browserstack_driver
from scraping.elpais_scraper import fetch_articles
from translation.google_translator import translate_to_english
from analysis.text_analyzer import analyze_titles
from config.config import CAPABILITIES
import time

def translate_parallel(titles):
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(translate_to_english, title): i for i, title in enumerate(titles)}
        results = [''] * len(titles)
        for future in as_completed(futures):
            idx = futures[future]
            try:
                results[idx] = future.result()
            except:
                results[idx] = titles[idx]
    return results

def show_results(articles, translations, analysis):
    for i, (article, translation) in enumerate(zip(articles, translations), 1):
        print(f"\nArticle {i}:")
        print(f"  Spanish Title: {article['title']}")
        print(f"  English Title: {translation}")
        print(f"  Spanish Content: {article['content']}")
        if article.get('image_url'):
            print(f"  Image: {article['image_path']}")
    
    # Show repeated words for this specific test
    repeated_words = analysis.get('repeated_words', {})
    if repeated_words:
        print(f"\n📊 Words repeated more than twice in this test:")
        for word, count in sorted(repeated_words.items(), key=lambda x: x[1], reverse=True):
            print(f"   '{word}': {count} times")
    else:
        print(f"\n📊 No words repeated more than twice in this test")

def create_result(test_type, articles, translations, analysis, browser=None):
    return {
        "test_type": test_type,
        "browser": browser,
        "articles_found": len(articles),
        "articles": articles,
        "translated_titles": translations,
        "word_analysis": analysis,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

def run_local_test():
    print("🔧 Starting local test...")
    try:
        browser = get_local_driver()
        articles = fetch_articles(browser)
        if not articles:
            return None
        
        titles = [a['title'] for a in articles]
        translations = translate_parallel(titles)
        analysis = analyze_titles(translations)
        show_results(articles, translations, analysis)
        browser.quit()
        
        print(f"✅ Local test completed! Found {len(articles)} articles")
        return create_result("local", articles, translations, analysis)
    except Exception as e:
        print(f"❌ Local test failed: {e}")
        return None

def run_browserstack_test(config):
    from config.config import BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY
    
    browser_name = config.get('browserName', config.get('device', 'Unknown'))
    print(f"🌐 Testing {browser_name}...")
    
    # Check credentials
    if not BROWSERSTACK_USERNAME or not BROWSERSTACK_ACCESS_KEY:
        print(f"❌ {browser_name} failed: BrowserStack credentials not configured")
        return None
    
    try:
        browser = get_browserstack_driver(config.copy())
        articles = fetch_articles(browser)
        if not articles:
            browser.quit()
            return None
        
        titles = [a['title'] for a in articles]
        translations = translate_parallel(titles)
        analysis = analyze_titles(translations)
        browser.quit()
        
        print(f"✅ {browser_name} completed!")
        return create_result("browserstack", articles, translations, analysis, browser_name)
    except Exception as e:
        print(f"❌ {browser_name} failed: {e}")
        return None

def run_all_browsers():
    from config.config import BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY
    
    # Check if credentials are available
    if not BROWSERSTACK_USERNAME or not BROWSERSTACK_ACCESS_KEY:
        print("⚠️  BrowserStack credentials not found - skipping cloud tests")
        print("   Add BROWSERSTACK_USERNAME and BROWSERSTACK_ACCESS_KEY to .env file to enable cloud testing")
        return []
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(run_browserstack_test, config): config for config in CAPABILITIES}
        results = []
        for future in as_completed(futures):
            result = future.result()
            if result:
                results.append(result)
    return results

def main():
    print("🚀 EL PAÍS SCRAPING")
    print("=" * 40)
    
    all_results = []
    
    # Local test
    local_result = run_local_test()
    if local_result:
        all_results.append(local_result)
    
    # BrowserStack tests
    browser_results = run_all_browsers()
    all_results.extend(browser_results)
    
    # Print final results as JSON
    final_summary = {
        "total_tests": len(all_results),
        "results": all_results,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Summary
    print(f"\n📋 SUMMARY: {len(all_results)} tests completed")
    
    print("\n" + "="*50)
    print("📋 FINAL RESULTS JSON:")
    print("="*50)
    import json
    print(json.dumps(final_summary, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()