from collections import Counter
import re

def extract_keywords(text):

    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())

    common_words = ["with","that","this","have","from","your","will"]

    filtered = [word for word in words if word not in common_words]

    freq = Counter(filtered)

    return freq.most_common(10)