def wczytaj_pytania():
    # wczytuje pytania i odpowiedzi z pliku
    with open('pytania.txt', encoding='utf-8') as pyt:
        return [linia.strip() for linia in pyt]

def wczytaj_wygrane():
    # wczytuje kolejne wygrane z pliku
    with open('kolejne_wygrane.txt', encoding='utf-8') as f:
        return [linia.strip() for linia in f]

def dodaj_pytanie():
    # dodaje pytanie do pliku
    with open('pytania.txt', 'a', encoding='utf-8') as pyt:
        pytanie = input("Podaj treść pytania: ")

        odpowiedzi = {}
        for litera in ("a", "b", "c", "d"):
            while True:
                odp = input(f"Podaj odpowiedź {litera}): ").strip()
                if odp == "":
                    print("Odpowiedź nie może być pusta.")
                elif odp in odpowiedzi.values():
                    print("Odpowiedź nie może się powtarzać.")
                else:
                    odpowiedzi[litera] = odp
                    break

        while True:
            prawidlowa = input("Podaj poprawną odpowiedź (a/b/c/d): ").lower()
            if prawidlowa in ("a", "b", "c", "d"):
                break
            print("Niepoprawny wybór.")

        pyt.write(f"\n{pytanie}\n")

        for litera, odp in odpowiedzi.items():
            pyt.write(f"{litera}) {odp}\n")

        pyt.write(f"{prawidlowa})")
