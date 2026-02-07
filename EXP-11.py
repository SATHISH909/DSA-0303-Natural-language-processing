# Example sentence
w = "John runs".split()
i = 0
def S():
    return NP() and VP() and i == len(w)
def NP():
    global i
    if i < len(w) and w[i] == "John":
        i += 1
        return True
    return False
def VP():
    global i
    if i < len(w) and w[i] == "runs":
        i += 1
        return True
    return False
if S():
    print("Valid Sentence")
else:
    print("Invalid Sentence")
