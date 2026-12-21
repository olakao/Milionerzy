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
    prawidłowa = lista_pyt_odp[5 + lista_rand_nr_pyt[nr_pyt] * 6][:1]
    lista.append(prawidłowa)
    typ_przyjaciela = random.randint(1,3)
    if typ_przyjaciela == 1:
        print("Twojemu miłemu przyjacielowi wydaje się że odpowiedź to:", end=" ")
    if typ_przyjaciela == 2:
        print("Twój inteligentny przyjaciel wykonbinował, że odpowiedź to:", end=" ")
    if typ_przyjaciela == 3:
        print("Twój obeznany w temacie przyjaciel twierdzi, że odpowiedź to:", end=" ")
    if typ_przyjaciela == 2:
        lista.extend(prawidłowa * 10)
    if typ_przyjaciela == 3:
        lista.extend(prawidłowa * 20)
    random.shuffle(lista)
    print(lista[1])
