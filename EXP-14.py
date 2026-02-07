s = "John runs".split()
sing = ["He", "She", "John"]
plur = ["They", "We", "I"]
sverb = ["runs", "eats", "likes"]
pverb = ["run", "eat", "like"]
if len(s) < 2:
    print("Invalid sentence")
else:
    sub = s[0]
    verb = s[1]
    if sub in sing and verb in sverb:
        print("Agreement Correct")
    elif sub in plur and verb in pverb:
        print("Agreement Correct")
    else:
        print("Agreement Wrong")
