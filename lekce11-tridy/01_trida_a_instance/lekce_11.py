class Osoba:
    def __init__(self, jmeno, datum, pohlavi, hmotnost):
        self.jmeno = jmeno
        self.datum_narozeni = datum
        self.pohlavi = pohlavi
        self.hmotnost = hmotnost

platon = Osoba("Platon", "21.01.2025", "M", 3770)
alex = Osoba("Alex", "24.01.2024", "M", 3670)
print(platon.jmeno)
print(alex.jmeno)


class Osoba:
    def __init__(self, jmeno, datum, pohlavi, hmotnost):
        self.jmeno = jmeno
        self.datum_narozeni = datum
        self.pohlavi = pohlavi
        self.hmotnost = hmotnost
    def predstaveni(self):
        print(f"Jmenuji se {self.jmeno}")

    def priber(self, prirustek):
        if prirustek > 0:
            self.hmotnost += prirustek
        else:
            print("Pro snizeni pouzit metodu zhubni")

    def vaha(self, jednotky):
        if jednotky == "kg":
            return self.hmotnost / 1000
        elif jednotky == "g":
            return self.hmotnost
        else:
            print("Jednotky musi byt v 'kg' nebo 'g' vraci gramy")
            return self.vaha("g")

    def zvaz(self):
        print(f"{self.jmeno} vazi {self.hmotnost} gramu")

platon = Osoba("Platon", "21.01.2025", "M", 3770)
alex = Osoba("Alex", "24.01.2024", "M", 3670)
#print(platon.jmeno)
#print(alex.jmeno)

platon.predstaveni()
alex.predstaveni()

platon.priber(-2000)
platon.zvaz()