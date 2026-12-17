def unos():
    trosak = input("Unesite trosak: ")
    kategorija = input("Unesite kategoriju: ")
    unos_iznosa = input("Unesite iznos: ").replace("din", "").replace(" ", "")
    unos_iznosa = unos_iznosa.replace(".", "").replace(",", ".")
    try:
        iznos = float(unos_iznosa)
    except ValueError:
        print("Iznos mora biti broj.")
        return
    

    with open("troskovi.txt", "a") as file:
        file.write(f"{trosak}, {kategorija}, {iznos}\n")




def prikazi_troskove():
    try:
        with open("troskovi.txt", "r") as file:
            troskovi = file.readlines()
    except FileNotFoundError:
        print("Fajl troskovi.txt ne postoji.")
        return

    print("Troskovi: ")
    for trosak in troskovi:
        print(trosak.strip())



def total():
    try:
        with open("troskovi.txt", "r") as file:
            troskovi = file.readlines()
    except FileNotFoundError:
        print("Fajl troskovi.txt ne postoji.")
        return

    ukupno = 0
    for trosak in troskovi:
        delovi = trosak.strip().split(", ")
        if len(delovi) == 3:
            iznos = float(delovi[2])
            ukupno += iznos

    print(f"Ukupni troskovi: {ukupno}")


def filtriraj_po_kategoriji():
    kategorija = input("Unesite kategoriju za filtriranje: ")

    try:
        with open("troskovi.txt", "r") as file:
            troskovi = file.readlines()
    except FileNotFoundError:
        print("Fajl troskovi.txt ne postoji.")
        return

    print(f"Troskovi u kategoriji '{kategorija}':")
    for trosak in troskovi:
        delovi = trosak.strip().split(", ")
        if len(delovi) == 3 and delovi[1].lower() == kategorija.lower():
            print(trosak.strip())

def brisanje_troskova():
    trosak_za_brisanje = input("Unesite naziv troska koji zelite da obrisete: ")

    try:
        with open("troskovi.txt", "r") as file:
            troskovi = file.readlines()
    except FileNotFoundError:
        print("Fajl troskovi.txt ne postoji.")
        return

    with open("troskovi.txt", "w") as file:
        for trosak in troskovi:
            delovi = trosak.strip().split(", ")
            if len(delovi) == 3 and delovi[0].lower() != trosak_za_brisanje.lower():
                file.write(trosak)

    print(f"Trosak '{trosak_za_brisanje}' je obrisan (ako je postojao).")




while True:
    izbor = input("Unesite:\n 1) za prikaz ukupnih troskova\n 2) za novi trosak\n 3) za filtriranje po kategoriji\n 4)brisanje troska\n 5) za izlaz\nIzbor: ")

    if izbor == "1":
        total()
    elif izbor == "2":
        unos()
        prikazi_troskove()
        total()
    elif izbor == "3":
        filtriraj_po_kategoriji()
    elif izbor == "4":
        brisanje_troskova()
    elif izbor == "5":
        print("Izlaz iz programa.")
        break
    else:
        print("Izabrali ste nepostojecu opciju.")

