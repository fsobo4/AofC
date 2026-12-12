n=0

buttons = {"1": lambda n: int(str(n).replace("1", "9")),
           "2": lambda n: n*5,
           "3": lambda n: n//3,
           "4": lambda n: int(str(n)+str(2)),
           "5": lambda n: int(str(n).replace("0", "8")),
           "6": lambda n: n*7,
           "7": lambda n: n//10,
           "8": lambda n: int(format(n,"o")),
           "9": lambda n: int(str(n)+str(9))
}

def combo(n):
    res_set = []
    for q in buttons.values():
        n1 = q(n)
        res_set.add(q(n))
        for r in buttons.values():
            n2 = r(n1)
            res_set.add(n2)
            for s in buttons.values():
                n3 = s(n2)
                res_set.add(n3)
    return(res_set)

results_1a = combo(n)
print(results_1a)

results_1 = set(results_1a)
print(results_1a)

sum(results_1)

def allpos(n):
    seen = {0}
    try_these = [0]
    while try_these:
        current = try_these.pop()
        for i in buttons.values():
            n1 = i(current)
            if n1 < 10000 and n1 not in seen:
                seen.add(n1)
                try_these.append(n1)
    return(seen)

results_2a = allpos(n)
results_2 = sum(results_2a)
print(results_2)
