import re
s = "John is running fast"
for w in s.split():
    if re.search("ing$", w):
        print(w, "VBG")
    elif re.search("ly$", w):
        print(w, "RB")
    elif re.search("s$", w):
        print(w, "NNS")
    else:
        print(w, "NN")
