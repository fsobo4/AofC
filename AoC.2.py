ref = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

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


def calcx(entry):
    path=["r"] + entry
    positions = [ref[stop] for stop in path]
    d=0

    for i in range(1,len(positions)):
        prev = positions[i - 1]
        curr = positions[i]
        step=[(i, ref[i]) for [i] in next]   
        path.append(step)
        if curr == prev:
            d+=6
        elif curr > prev:
            d += curr - prev
        else: 
            d += 6 - abs(curr-prev)
    print(d)

calcx(mins)

ordered = mine.sort
