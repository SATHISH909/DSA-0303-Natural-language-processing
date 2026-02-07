s = "I like to play"
tags = []
for w in s.split():
    tags.append([w,"NN"])
for i in range(len(tags)):
    if tags[i][0].endswith("ing"):
        tags[i][1] = "VBG"
    if i>0 and tags[i-1][0]=="to":
        tags[i][1] = "VB"
print(tags)
