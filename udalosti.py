import datetime

class Udalost:
    def __init__(self, cas, trvani, nazev):
        hh, mm = cas.split(":")
        self.cas = datetime.datetime.now().replace(hour=int(hh), minute=int(mm))
        self.nazev = nazev
        self.trvani = datetime.datetime.now().replace(hour=int(hh) + int(trvani)//60, minute=int(mm))


if __name__ == "__main__":
    seznam = []
    while True:
        vstup = input("Zadej událost (hh:mm - nazev): ")
        if vstup == "q":
            break
        try:
            if "-" in vstup:
                cas, trvani, nazev = vstup.split("-", 1)
            else:
                cas, trvani, nazev = vstup.split(" ", 1)

        except ValueError:
            print("Chyba")
            continue
        u = Udalost(cas, trvani, nazev)
        seznam.append(u)
        ordered = sorted(seznam, key=lambda x: x.cas)
        for u in ordered:
            print(u.cas, u.trvani, u.nazev)