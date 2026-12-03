import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
# print(data[0])


# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!






""" def printnames():
    for pokemon in data:
        print(pokemon['name']['english'])
printnames()
 """




""" print("Choose Language, either english, japanese, chinese, or french")
language = str(input())



def printnames():
    for pokemon in data:
        print(pokemon['name'][language])
printnames()
 """



""" 
def pokemontypes():
    print("type a pokemon type")
    chosentype = str(input())
    better_chosentype = chosentype.capitalize()
    yay = False

    for pokemon in data:
        if better_chosentype in pokemon["type"]:
            print(pokemon["name"]["english"])
            yay = True

    if yay == False:
        print("No data values matched the chosen type")

pokemontypes()
 """






def searchpokemon():
    print("search for a pokemon")
<<<<<<< HEAD
    search = str(input()).lower()
=======
    search = str(input())
    better_search = search.capitalize()

>>>>>>> 74182ad3685004a860d4816d950bf142937501a3
    nay = False



    for pokemon in data:
<<<<<<< HEAD
        pokemon["name"]["english"].lower()
        for letter in pokemon:
            if search in pokemon["name"]["english"]:
=======
            if better_search in pokemon["name"]["english"]:
>>>>>>> 74182ad3685004a860d4816d950bf142937501a3
                print(pokemon["name"]["english"])
                nay = True
    if nay == False:
        print("No pokemon could be found")


searchpokemon()












# users = [

# {"name": "Alice", "role" : "admin"},
# {"name": "Bob", "role": "admin"},
# ]


# for user in users:
#     try:
#         if user["role"] == "admin":
#             print(user)
#     except KeyError:
