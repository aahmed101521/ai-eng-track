from pathlib import Path

path = Path("tiny.txt")
words = path.read_text(encoding="utf-8").lower().split() 
print(words)
print(len(words)) # total words
print(len(set(words))) # total unique words

word_totals = {}

for word in words:
    if word in word_totals:
        word_totals[word] += 1
    else:
        word_totals[word] = 1
        
print(word_totals)

ranked = sorted(word_totals.items(), key = lambda pair:pair[1], reverse = True)
print(ranked)

def read_words(filename: str) -> list[str]:
    path = Path(filename)
    words = path.read_text(encoding="utf-8").lower().split()
    return words