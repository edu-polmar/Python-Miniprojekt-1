import random

def ladda_citat():  #Läser in citat från filen och returnerar som en lista. Om filen inte finns, returnerar en tom lista.
    try:
        with open("citat.txt", "r", encoding="utf-8") as fil:
            return fil.readlines()
    except:
        return []
    
def spara_citat(citat_lista): #Sparar citat från listan till filen, varje citat på en ny rad.
    with open("citat.txt", "w", encoding="utf-8") as fil:
        for citat in citat_lista:
            fil.write(citat + "\n")

def visa_citat(citat_lista): #Visar alla citat i listan. Om listan är tom, skriver ut ett meddelande.
    if not citat_lista:
        print("Inga citat ännu.")
    else:
        for i, citat in enumerate(citat_lista, 1):
            print(f"{i}. {citat.strip()}")

def lagg_till_citat(citat_lista): #Lägger till ett nytt citat i listan. Användaren uppmanas att skriva in citatet och författaren. Det nya citatet formateras och läggs till i listan, sedan sparas listan till filen.
    text = input("Skriv citat: ")
    forfattare = input("Författare: ")

    nytt_citat = f'"{text}" - {forfattare}'
    citat_lista.append(nytt_citat)

    spara_citat(citat_lista)

def slump_citat(citat_lista): #Visar ett slumpmässigt citat från listan. Om listan är tom, skriver ut ett meddelande.
    if citat_lista:
        print(random.choice(citat_lista))
    else:
        print("Inga citat att visa.")

def ta_bort_citat(citat_lista): #Visar alla citat och låter användaren välja vilket citat de vill ta bort genom att ange numret. Om det angivna numret är giltigt, tas citatet bort från listan och listan sparas till filen. Om numret är ogiltigt, visas ett felmeddelande.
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

def redigera_citat(citat_lista): #Visar alla citat och låter användaren välja vilket citat de vill redigera genom att ange numret. Om det angivna numret är giltigt, uppmanas användaren att skriva in den nya texten och författaren för citatet. Det valda citatet uppdateras i listan och listan sparas till filen. Om numret är ogiltigt, visas ett felmeddelande.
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

def sok_citat(citat_lista): #Låter användaren söka efter citat genom att ange ett sökord. Programmet söker igenom alla citat i listan och visar de som innehåller sökordet. Sökningen är inte skiftlägeskänslig. Om inga citat matchar sökordet, visas ett meddelande.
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

def meny(): #Huvudmenyn för programmet. Den laddar in citaten från filen och visar en meny med olika alternativ för att hantera citaten. Användaren kan välja att visa alla citat, lägga till ett nytt citat, visa ett slumpmässigt citat, ta bort ett citat, redigera ett citat, söka efter citat eller avsluta programmet. Beroende på användarens val, anropas motsvarande funktion för att utföra den valda åtgärden.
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
