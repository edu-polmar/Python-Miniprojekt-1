import random

def ladda_citat():
    try:
        with open("citat.txt", "r", encoding="utf-8") as fil:
            return fil.readlines()
    except:
        return []
    
def spara_citat(citat_lista):
    with open("citat.txt", "w", encoding="utf-8") as fil:
        for citat in citat_lista:
            fil.write(citat + "\n")

def visa_citat(citat_lista):
    if not citat_lista:
        print("Inga citat ännu.")
    else:
        for i, citat in enumerate(citat_lista, 1):
            print(f"{i}. {citat.strip()}")

def lagg_till_citat(citat_lista):
    text = input("Skriv citat: ")
    forfattare = input("Författare: ")

    nytt_citat = f'"{text}" - {forfattare}'
    citat_lista.append(nytt_citat)

    spara_citat(citat_lista)

def slump_citat(citat_lista):
    if citat_lista:
        print(random.choice(citat_lista))
    else:
        print("Inga citat att visa.")

def ta_bort_citat(citat_lista):
    visa_citat(citat_lista)
    try:
        index = int(input("Ange numret på citatet du vill ta bort: ")) - 1
        if 0 <= index < len(citat_lista):
            del citat_lista[index]
            spara_citat(citat_lista)
            print("Citat borttaget.")
        else:
            print("Ogiltigt nummer.")
    except ValueError:
        print("Vänligen ange ett giltigt nummer.")

def redigera_citat(citat_lista):
    visa_citat(citat_lista)

    try:
        index = int(input("Vilket citat vill du ändra? ")) - 1
        if 0 <= index < len(citat_lista):
            ny_text = input("Nytt citat: ")
            ny_forfattare = input("Ny författare: ")

            citat_lista[index] = f'"{ny_text}" - {ny_forfattare}'
            spara_citat(citat_lista)

        else:
            print("Ogiltigt nummer.")
    except ValueError:
        print("Ogiltigt input.")

def sok_citat(citat_lista):
    sokord = input("Sök efter: ").lower()

    resultat = []
    for citat in citat_lista:
        if sokord in citat.lower():
            resultat.append(citat)

    if resultat:
        for i, citat in enumerate(resultat, 1):
            print(f"{i}. {citat}")
    else:
        print("Inga träffar.")

def meny():
    citat_lista = ladda_citat()

    while True:
        print("\n1. Visa alla citat")
        print("2. Lägg till citat")
        print("3. Visa slumpmässigt citat")
        print("4. Ta bort citat")
        print("5. Redigera citat")
        print("6. Sök citat")
        print("7. Avsluta")

        val = input("Välj: ")

        if val == "1":
            visa_citat(citat_lista)
        elif val == "2":
            lagg_till_citat(citat_lista)
        elif val == "3":
            slump_citat(citat_lista)
        elif val == "4":
            ta_bort_citat(citat_lista)
        elif val == "5":
            redigera_citat(citat_lista)
        elif val == "6":
            sok_citat(citat_lista)
        elif val == "7":
            print("Avslutar programmet.")
            break
        else:
            print("Ogiltigt input, försök igen.")


meny()
