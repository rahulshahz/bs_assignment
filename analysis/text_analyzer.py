from collections import Counter
import re

def extract_words(text):
    return re.findall(r'\w+', text.lower())

def find_repeated_words(titles):
    if not titles:
        return {}
    
    words = []
    for title in titles:
        words.extend(extract_words(title))
    
    word_counter = Counter(words)
    return {word: count for word, count in word_counter.items() if count > 2}

def analyze_titles(titles):
    return {
        "total_titles": len(titles),
        "repeated_words": find_repeated_words(titles)
    }