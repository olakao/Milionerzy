import random

def pol_na_pol(nr_pyt: int, lista_pyt_odp: list[str], lista_rand_nr_pyt: list[int]) -> None:
    # koło ratunkowe 50 na 50
    nr_pytania = lista_rand_nr_pyt[nr_pyt] * 6

    odpowiedzi = lista_pyt_odp[nr_pytania + 1:nr_pytania + 5]

    poprawna = lista_pyt_odp[nr_pytania + 5]
    rand_bledna = random.choice([i for i in odpowiedzi if i[:1] != poprawna])

    for i in odpowiedzi:
        if i[:1] == poprawna or i == rand_bledna:
            print(i)

def publiczność():
    # koło ratunkowe Pytanie do randomowej publiczności
    a = random.randint(1,100)
    b = random.randint(1,100-a)
    c = random.randint(1,100-a-b)
    print("Twoja randomowa publiczność odpowiada:")
    print("a)", a,"%, b)", b, "%, c)", c, "%, d)", 100-a-b-c, "%")

def przyjaciel(nr_pyt: int, lista_pyt_odp: list[str], lista_rand_nr_pyt: list[int]) -> None:
    # koło ratunkowe Pytanie do przyjaciela, 3 stopnie zaawansowania przyjaciela
    lista = ["a","b","c","d"]

    poprawna = lista_pyt_odp[(lista_rand_nr_pyt[nr_pyt] * 6) + 5][:1]

    typ_przyjaciela = random.randint(1,3)

    match typ_przyjaciela:
        case 1:
            print("Twojemu miłemu przyjacielowi wydaje się że odpowiedź to:", end=" ")
            lista.append(poprawna)
        case 2:
            print("Twój inteligentny przyjaciel wykombinował, że odpowiedź to:", end=" ")
            lista.extend(poprawna * 10)
        case 3:
            print("Twój obeznany w temacie przyjaciel twierdzi, że odpowiedź to:", end=" ")
            lista.extend(poprawna * 20)

    random.shuffle(lista)

    print(lista[1])
