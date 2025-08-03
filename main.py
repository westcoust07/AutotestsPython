import requests


URL = 'https://api.pokemonbattle.ru/v2'
token = 'ab0dad15d1ee8cc45a3ddd1750bb9550'
headers = {'Content-Type':'application/json', 'trainer_token': token}

body_confirmation = {
    "trainer_token": token
}

body_create = {
    "name": "Бульбазавр",
    "photo_id": 12
}

#Создание покемона
response_create = requests.post(url = f'{URL}/pokemons', headers = headers, json = body_create)
print(response_create.text)

response_id = response_create.json()['id']

rename_body = {
    "pokemon_id": response_id,
    "name": "КрасивоеИмя",
    "photo_id": 2
}
#Переименовываем покемона
rename_pokemon = requests.put(url = f'{URL}/pokemons', headers = headers, json = rename_body)
print( rename_pokemon.text)

body_add_pokeball = {
    "pokemon_id": response_id
}
#Добавить в покебол
add_pokeball = requests.post(url = f'{URL}/trainers/add_pokeball', headers = headers, json = body_add_pokeball)
print(add_pokeball.text)