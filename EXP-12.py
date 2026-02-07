grammar = {
"S":[["NP","VP"]],
"NP":[["John"]],
"VP":[["runs"]]
}
def parse(s):
    return s=="John runs"
print(parse("John runs"))
