

import requests

def get_pokemon(pokemon_identifier):

    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_identifier}"
    
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        pokemon = {
        'name': data ['name'],
        "pokemon_id" : data["id"],
        "hp" : data["stats"][0]['base_stat'],
        "attack" : data["stats"][1]['base_stat'],
        "pokemon_type" : data["types"][0]["type"]["name"],
        "sprite_url" : data["sprites"]["other"]["dream_world"]["front_default"],
        }
        return pokemon
    else:
        print(f"We didn't catch {pokemon_identifier} this time.")
        return None