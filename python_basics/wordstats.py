from pathlib import Path

def read_words(filename: str) -> list[str]:
    path = Path(filename)
    words = path.read_text(encoding="utf-8").lower().split()
    return words
words = read_words("tiny.txt")
print(words)
print(len(words)) # total words
print(len(set(words))) # total unique words

def total_words(words:list[str]) -> dict[str, int]:
    word_totals = {}

    for word in words:
        if word in word_totals:
            word_totals[word] += 1
        else:
            word_totals[word] = 1
        
    return word_totals

word_totals = total_words(words)

ranked = sorted(word_totals.items(), key = lambda pair:pair[1], reverse = True)
print(ranked)

