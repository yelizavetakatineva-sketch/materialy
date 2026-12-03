teploty = [
    [12, 14, 11, 9, 10, 13, 15],
    [8, 7, 9, 12, 14, 16, 15],
]
print(teploty)
print(len(teploty))   

print(teploty[1][2])

teploty [0][0] = -5

print(teploty)

nejvysi = teploty[0][0]
nejvysi_tyden = 0
nejvysi_den = 0
i = 0 
for tyden in teploty:
    j = 0 
    for den in tyden:
        if den > nejvysi:
            nejvysi = den
            nejvysi_tyden = i
            nejvysi_den = j
        j = j + 1
    i = i + 1 

print(nejvysi, nejvysi_tyden, nejvysi_den)

for i, prvek in enumerate("Ahoj"):
    print(i, prvek)

print()
seznam = ["A", "B", "C"]
for i, prvek in enumerate(seznam):
    print(i , prvek)