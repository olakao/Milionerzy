import milionerzy, praca_na_plikach, sys
from format import bold, blue, end

print(bold + "Witaj w naszym wspaniałym świecie Milionerów!" + end)

def menu():
    while True:
        print("\t1. Chcę zagrać w " + blue + bold + "Milionerów" + end + "! \
             \n\t2. Chcę dodać pytanie do pliku. \
             \n\t3. Chcę wyjść z programu :(")

        try:
            opcja = int(input("Którą opcję wybierasz? "))

            match opcja:
                case 1:
                    milionerzy.graj()
                case 2:
                    praca_na_plikach.dodaj_pytanie()
                case 3:
                    sys.exit("Wybrałeś opcję wyjścia z programu")
                case _:
                    print("Przykro mi, nie ma takiej opcji")

        except ValueError:
            print("Przykro mi, nie ma takiej opcji")
