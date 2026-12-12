import re
from collections import Counter

def analyse_text():
    print("\n--- TEXT ANALYSER ---")
    print("Paste text below. Finish with a line containing only END.")
    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)
    text = "\n".join(lines)
    words = re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE)
    sentences = [part for part in re.split(r"[.!?]+", text) if part.strip()]
    counts = Counter(word.casefold() for word in words)
    print("\n--- RESULTS ---")
    print(f"Words                  : {len(words)}")
    print(f"Characters             : {len(text)}")
    print(f"Characters (no spaces) : {sum(not char.isspace() for char in text)}")
    print(f"Lines                  : {len(lines)}")
    print(f"Sentences (approx.)    : {len(sentences)}")
    print("Most common words:")
    for word, count in counts.most_common(5):
        print(f"  {word}: {count}")
