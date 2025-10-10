import requests, random
import json
from get_poke_fun import get_pokemon


def has_chance(chance_percent):
    random_number = random.randint(1, 100)
    return random_number <= chance_percent

class Pokémon:
    def __init__(self, name, pokemon_id, hp, attack, sprite_url, pokemon_type):
        self.name = name
        self.pokemon_id = pokemon_id
        self.hp = hp
        self.attack = attack
        self.sprite_url = sprite_url
        self.pokemon_type = pokemon_type

    def info(self):
        print(f"========== {self.name.title()}'s Info============")
        print(f"ID: {self.pokemon_id}")
        print(f"Stats: HP: {self.hp} Attack- {self.attack}")
        print(f"Type: {self.pokemon_type}")
        print(f"Sprite: {self.sprite_url}")

class Player:
    def __init__(self,name):
        self.name = name
        self.team = []


    def add_pokemon(self, pokemon):
        if len(self.team) < 6:
            self.team.append(pokemon)
            print(f"{pokemon.name.title()} has been added to the team!")
            return
        else:
            print("You have too many players! Max team is 6.")
            return
        
    def  remove_pokemon(self, index):
        if len(self.team) and index >=0 and index < len(self.team):
            pokemon = self.team.pop(index)
            print(f"Successfully released {pokemon.name} back into the wild.")
            return
        else:
            print("Invaild index")

class PokémonGame:
    def __init__(self):
        self.player = None
        self.wild_pokemon = None

    def start_game(self):
        print("Welcome to Pokémon CLI")
        name = input("Whats your name adventurer? ")
        self.player = Player(name)

        print(f"Welcome {self.player.name}!")
        self.choose_starter()

    def choose_starter(self):
        starters = {
            1: "Bulbasaur",
            2: "Charmander",
            3: "Squirtle"
        }
        while True:
            try:
                print("Choose your starting Pokémon!")
                print("1. Bulbasaur")
                print("2. Charmander")
                print("3. Squirtle")
                choice = int(input(f"Enter 1, 2, or 3: "))

                if choice in starters:
                    pokemon_name = starters[choice]
                    poke_dict = get_pokemon(pokemon_name)
                    if poke_dict:
                        pokemon = Pokémon(**poke_dict)
                        self.player.add_pokemon(pokemon)
                        print(f"You have chosen {pokemon_name}! What a great choice!")
                        break
                    else:
                        print("Invalid choice. Please pick 1, 2, or 3. ")
            except ValueError:
                print("Invalid input. Please enter a number. ")

        self.main_game_loop()            
            # poke_name = input("Enter your pokemon's name:")
            # poke_dict = get_pokemon(poke_name)
            # if poke_dict:
            #     pokemon = Pokemon(** poke_dict)
            #     self.player.add_pokemon(pokemon)
            #     break
            
        # self.main_game_loop()
    def go_hunting(self):
        random_id = random.randint(1, 1000)
        poke_dict = get_pokemon(random_id)
        if poke_dict:
            print(f"You have encountered a {poke_dict['name']}!")
            if poke_dict:
                choice = input(f"What would you like to do? 1.) Try to catch or 2.) Flee \n")
                if choice == 1:
                    catch_chance = 25
                    if has_chance(catch_chance):
                        print("You got a great catch! The Pokémon joined your team!")
                        pokemon = Pokémon(**poke_dict)
                        self.player.add_pokemon(pokemon)
                        for attribute, value in poke_dict.items():
                            print(f"{attribute.replace('_', ' ').title()}: {value}")
                    else:
                        print("The Pokemon ran away.")           
                elif choice == 2:
                    print("You have chosen the cowards choice.")    
        else:
            print("You searched for a Pokémon, but none were found.")

    def export_to_html(self):
        if not self.player.team:
            print("Your team is empty! Catch some Pokémon first.")
            return

        filename = "pokemon_team.html"
        with open(filename, "w", encoding="utf-8") as f:
            # HTML Head and Styling
            f.write("<!DOCTYPE html>\n")
            f.write("<html lang='en'>\n<head>\n")
            f.write("    <meta charset='UTF-8'>\n")
            f.write("    <meta name='viewport' content='width=device-width, initial-scale=1.0'>\n")
            f.write(f"    <title>{self.player.name}'s Pokémon Team</title>\n")
            f.write("""
    <style>
        body { font-family: 'Arial', sans-serif; background-color: #f4f4f9; color: #333; margin: 0; padding: 20px; }
        h1 { text-align: center; color: #e3350d; text-transform: uppercase; letter-spacing: 2px; }
        .container { display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; }
        .pokemon-card { background-color: #fff; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); overflow: hidden; text-align: center; width: 250px; transition: transform 0.2s; }
        .pokemon-card:hover { transform: scale(1.05); }
        .pokemon-card img { width: 150px; height: 150px; padding: 10px; }
        .pokemon-card h2 { margin: 10px 0; font-size: 1.5em; text-transform: capitalize; }
        .pokemon-card p { margin: 5px 0; color: #555; }
        .pokemon-card .type { font-style: italic; color: #888; }
    </style>
""")
            f.write("</head>\n<body>\n")
            f.write(f"<h1>{self.player.name}'s Pokémon Team</h1>\n")
            f.write("<div class='container'>\n")

            # Add a card for each Pokémon
            for pokemon in self.player.team:
                f.write("<div class='pokemon-card'>\n")
                f.write(f"    <img src='{pokemon.sprite_url}' alt='Sprite of {pokemon.name}'>\n")
                f.write(f"    <h2>{pokemon.name}</h2>\n")
                f.write(f"    <p>HP: {pokemon.hp} | Attack: {pokemon.attack}</p>\n")
                f.write(f"    <p class='type'>Type: {pokemon.pokemon_type}</p>\n")
                f.write("</div>\n")

            f.write("</div>\n</body>\n</html>")
        print(f"\nSuccessfully exported your team to {filename}! Open this file in your browser to view your team.")

    def main_game_loop(self):
        while True:
         print(f"""
========== Pokémon Adventure - {self.player.name} =============
1.)Search for Pokémon
2.)View our Collection
3.)Remove Pokémon from collection
4.)Export Team to HTML
5.)Quit game
""")
         choice = input("What would you like to do? (1-5): ")
         if choice == "1":
            print("Let's go hunting! Good luck on your hunt for Pokémon!\n")
            self.go_hunting()
         elif choice == "2":
            print("Your current Team: ")
            for i, pokemon in enumerate(self.player.team):
                print(f"{pokemon.name}")
         elif choice == "3":
            print("Your current Team: ")
            for i, pokemon in enumerate(self.player.team):
                print(f"{i}: {pokemon.name}")
            try:
                index = int(input("Enter the number of the Pokémon to remove: "))
                self.player.remove_pokemon(index) 
            except (ValueError, IndexError):
                print("Invalid choice. Please enter a valid number.")
         elif choice == "4":
            self.export_to_html()
         elif choice == "5":
             print("Thanks for playing!")
             return
         else:
             print("Invlaid option.")

game = PokémonGame()
game.start_game()