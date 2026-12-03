# Kino – rezervace míst
#
# Postup je v souboru README.md a v krocích ve složce cviceni/.
# Funkce piš nahoru, hlavní program pod ně.
POCET_RAD = 5
POCET_SEDADEL = 8
def vytvor_sal(rady, mist):
    sal = []
    for cislo_rady in range(rady):
        rada = []
        for cislo_mista in range(mist):
            rada.append(None)
        sal.append(rada)

    return sal

def zobraz(sal):
    cisla_mist = []
    for cislo in range(1, len(sal[0]) + 1):
        cisla_mist.append(str(cislo))
    print(" " * 8 + " ".join(cisla_mist))

    for cislo_rady, rada in enumerate(sal, start=1):
        znaky = []
        for misto in rada:
            if misto is None:
                znaky.append(".")
            else:
                znaky.append("X")
        print(f"řada {cislo_rady}  " + " ".join(znaky))


sal = vytvor_sal(2, 4)
sal[1][2] = "Anna"
sal[1][3] = "Petra"
zobraz(sal)

def nacti_cislo(otazka, maximum):
    while True:
        odpoved = input(otazka).strip()

        if odpoved.isascii() and odpoved.isdigit():
            cislo = int(odpoved)
            if 1 <= cislo <= maximum:
                return cislo

        print(f"Napiš číslo od 1 do {maximum}.")