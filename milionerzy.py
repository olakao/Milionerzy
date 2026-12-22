import random, kola_ratunkowe, praca_na_plikach
from format import *

def graj():
    # zabawa w Milionerów
    print(underline + blue + 'Witaj w zabawie ' + bold + 'Milionerzy' + end)
    print(italics + 'Jesteś gotów?' + end)

    lista_pyt_odp = praca_na_plikach.wczytaj_pytania()    # lista pytań i odpowiedzi z pliku
    wygrane = praca_na_plikach.wczytaj_wygrane()          # lista kolejnych wygranych z pliku

    lista_rand_nr_pyt = []
    for i in range (len(lista_pyt_odp) // 6):
        lista_rand_nr_pyt.append(i)
    random.shuffle(lista_rand_nr_pyt)

    koła = ["50 na 50", "Pytanie do randomowej publiczności", "Pytanie do przyjaciela"]

    def zadaj_pyt(nr_pyt: int) -> bool:
        pytanie = lista_rand_nr_pyt[nr_pyt] * 6
        print()
        print(bold + lista_pyt_odp[pytanie] + end)
        for j in range(pytanie + 1, pytanie + 5):
            print(lista_pyt_odp[j])
        
        if koła:
            koło = input("   Czy chcesz skorzystać z koła ratunkowego? T/N: ").upper()
            if koło == "T":
                print("   Oto dostępne koła:")
                for j in range(len(koła)):
                    print(f"     {j + 1}. {koła[j]}")

                while True:
                    try:
                        nr_koła = int(input("   Podaj numer koła które wybierasz: "))-1

                        match koła[nr_koła]:
                            case "50 na 50":
                                kola_ratunkowe.pol_na_pol(nr_pyt, lista_pyt_odp, lista_rand_nr_pyt)
                            case "Pytanie do randomowej publiczności":
                                kola_ratunkowe.publiczność()
                            case "Pytanie do przyjaciela":
                                kola_ratunkowe.przyjaciel(nr_pyt, lista_pyt_odp, lista_rand_nr_pyt)

                        del koła[nr_koła]
                        break

                    except (ValueError, IndexError):
                        print("Przykro mi, nie ma takiego koła. Spróbuj ponownie.")

        while True:
            odpowiedź = input("Podaj którą odpowiedź uznajesz za prawidłową, a, b, c czy d? ").lower()
            if odpowiedź in ("a", "b", "c", "d"):
                break
            print("Nie ma takiej odpowiedzi, spróbuj jeszcze raz.")

        prawidłowa = lista_pyt_odp[pytanie+5][:1]

        if odpowiedź == prawidłowa:
            print(green + "Super! Twoja aktualna wygrana to " + wygrane[nr_pyt] + " zł" + end)
            return True
        else:
            print(red + "Przykro mi, prawidłowa odpowiedź to " + prawidłowa + end)
            return False

    for i in range(12):
        if i >= len(lista_rand_nr_pyt):
            print("Przepraszamy, pytania w pliku się skończyły, musimy przedwcześnie skończyć grę. Możesz użyć opcji dodaj pytanie do pliku.")
            break

        poziom = zadaj_pyt(i)

        if not poziom:
            if i < 2:
                print("Twoja wygrana to zero zł")
                break
            elif i < 7:
                print("Twoja wygrana to 2000 zł!")
                break
            else:
                print("Twoja wygrana to 50 000 zł!")
                break

        if i == 1: print('Gratulacje! Przekroczyłeś próg gwarantowany 2000 zł!\n')
        if i == 6: print('Gratulacje! Osiągnąłeś próg gwarantowany 50 000 zł!\n')
        if i == 11: print(bold + blue + 'WYGRAŁEŚ MILIONERÓW!!!' + end)
