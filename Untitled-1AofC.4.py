with open("/Users/fsobo15/Desktop/Git/AofC/aofc/AofC.4.txt") as file:
    a = file.read().splitlines()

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
        print(slots)
        fits = all(len(letters) <= 1 for letters in slots.values())
        if fits == True:
            print(p)
        print(fits)

c = "?v??b??"

b = printer(c)