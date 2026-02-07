import nltk
from nltk.stem import WordNetLemmatizer
nltk.download('wordnet')
nltk.download('omw-1.4')
lemmatizer = WordNetLemmatizer()
words = ["running", "cars", "better", "went"]
for word in words:
    print(word, "→", lemmatizer.lemmatize(word))

