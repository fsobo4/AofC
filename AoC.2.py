


ref = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

points = ["r", "o", "y", "g", "b", "v"]
for pos, point in enumerate(points, start=1):
    print(pos, point)


test = ["o", "b", "b", "v", "b"]

mine=list("vroryryvooyvvvgovvvvvvyroyvvgvggrggrvyvrgyovygogygorvgyvgoyvgoyovogvoovvoorogvvgooyyvvovooryoovooyvyyorvoovoogooovygvvvgoroooorgrvogggoyoyrvyggorvryvyyrvvyrrrygvorvrryygggygygyvgyvygygogrgooyvgyvgyrrovoogyggggoovoggogvrvvrrgyyorrogvgyvvvvrogovoygogorryyooryyvyvyyoggvrooyrgvorvorvvvogoovvovgyvrvyyggyvovggrvyrorryyorovogyogooorogoorgrvvoyryryyvoryvvryyyrygyvgvyyrovggvvryvvyvgvygyvyggroygogorovrvovgrvroovvgrvrvyoyggvyroorrvorogyvggvgogvvgyvryvvvyvovoooyyoyggvoryvyvvrvygvvvgrvvvygryyyoyrvoorrryygyyvvryvgovgrorvgyyvogrgyogoyovgvgvrrroggvvvgggvyryvgvygvrgvoooooovovrrvygvyyvrvvvvgovgrvrgovovvvvvryyvygrrygygryyrvvovrorvvvovogrovrggvygvvoyrrvvyovyoyvrvrvovroyyggrgoyrvyvgorvvyvvyvooygvyovoygyrvrgvvorrovrvrvyggryrvovgoogogyoyrvyyovgyrrvogygyygovrrvgvorrvroyoyrvyvroyrogrggvovyvovovgggvrgvvvgyoyovrorvgyygygvvvogygvyrggvvryvryyogvgoryyoggvgvovggyorryyoygvvryorogoyvoyvgvovyvvoogrgvyrgovvyogrvoovgygyryggrggvryryyrvygvrrggrgyyryvggovgvyoroorrrorvvvvvvrvyvgygvgyogoovyvvogoovogvvvroroyoggvorvogvyoogvrvvoovrvggrvroyyvygrovorvvvrgovvygvryovgvovyv")

def calcd(entry):
    path=["r"] + entry
    positions = [ref[stop] for stop in path]
    d=0

    for i in range(1,len(positions)):
        prev = positions[i - 1]
        curr = positions[i]
        step=[(i, ref[i]) for [i] in entry]   
        path.append(step)
        if curr == prev:
            d+=6
        elif curr > prev:
            d += curr - prev
        else: 
            d += 6 - abs(curr-prev)
    print(d)

calcd(mine)

s1=["r"]
s2=["o", "y", "g", "b", "v"]

mine1=list(filter(lambda x: x not in s1, mine))

mine2=list(filter(lambda x: x not in s2, mine))

mine1s=sorted(mine1, key=ref.get, reverse=True)

minef=mine2+mine1s

calcd(minef)
