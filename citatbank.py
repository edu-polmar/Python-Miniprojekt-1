import json


def start_message():
    print("1. Visa alla citat")
    print("2. Lägg till nytt citat")
    print("3. Visa slumpmässigt citat")
    print("4. Avsluta")
    option = input("Välj ett alternativ: ")
    return option

def show_all_quotes(filename):
    with open(filename, 'r') as file:
        quotes = json.load(file)
        for quote in quotes:
            print(f"{quote['quote']} - {quote['author']}")


def add_new_quote(filename):
    quote = input("Ange citatet: ")
    author = input("Ange författaren: ")
    new_quote = {"quote": quote, "author": author}
    with open(filename, 'r') as file:
        quotes = json.load(file)
    quotes.append(new_quote)
    with open(filename, 'w') as file:
        json.dump(quotes, file, indent=4)

start_message()

