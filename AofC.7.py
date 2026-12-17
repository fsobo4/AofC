with open("/Users/fsobo15/Desktop/Git/AofC/aofc/AofC.7.txt") as file:
    a = file.read().splitlines()
    a = [line.replace('-', ',') for line in a]
    a = [line.replace(',', ' ') for line in a]
a

