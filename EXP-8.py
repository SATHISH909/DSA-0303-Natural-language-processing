from collections import defaultdict
train = [("I","PRP"), ("love","VBP"), ("NLP","NNP"), ("love","VBP")]
count = defaultdict(dict)
for w, t in train:
    count[w][t] = count[w].get(t, 0) + 1
sentence = ["I", "love", "NLP"]
result = []
for w in sentence:
    result.append((w, max(count[w], key=count[w].get)))
print(result)
