import nltk
from nltk.stem import PorterStemmer
ps = PorterStemmer()
words = [
    "running",
    "jumps",
    "easily",
    "played",
    "studies",
    "connection",
    "programming",
    "happiness"
]
print("Original Word  ->  Stemmed Word")
print("--------------------------------")
for word in words:
    stemmed_word = ps.stem(word)
    print(word, " -> ", stemmed_word)
