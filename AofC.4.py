with open("/Users/fsobo15/Desktop/Git/AofC/aofc/AofC.4.txt") as file:
    a = file.read().splitlines()

with open("/Users/fsobo15/Desktop/Git/AofC/aofc/AofC.4.txt") as file:
    d = file.read().replace('\n', '')

print(type(a), a)

def printer(line):
    for p in range(1, 1+(len(line))):
        slots = {}
        for j, ch in enumerate(line):
            if ch == "?":
                continue
            s = j % p
            if s not in slots:
                slots[s] = set()
            slots[s].add(ch)
        fits = all(len(letters) <= 1 for letters in slots.values())
        if fits:
            return(p)

results_1a = [printer(seq) for seq in a]
print(results_1a)
results_1 = sum(results_1a)
print(results_1)

results_2 = printer(d)
print(results_2)
