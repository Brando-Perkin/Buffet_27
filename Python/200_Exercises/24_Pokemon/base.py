import requests

userdecision = input("Which Pokemon would you like to learn about? ")
pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/" + userdecision).json()

print("Name: " + str(pokemon["name"]))
print("Weight: " + str(pokemon["weight"]))
print("Height: " + str(pokemon["height"]))
print("Ability: " + str(pokemon["abilities"][1]["ability"]["name"]))
print("Base-Experience: " + str(pokemon["base_experience"]))