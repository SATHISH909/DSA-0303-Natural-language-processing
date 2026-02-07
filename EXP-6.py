import random
text = "nlp is easy and nlp is interesting"
words = text.split()
bigrams = [(words[i], words[i+1]) for i in range(len(words)-1)]
word = words[0]
result = [word]
for _ in range(5):
    next_words = [w2 for w1, w2 in bigrams if w1 == word]
    if next_words:
        word = random.choice(next_words)
        result.append(word)
print("Generated Text:", " ".join(result))
