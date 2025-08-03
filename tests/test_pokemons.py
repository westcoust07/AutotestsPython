import requests
import pytest


URL = 'https://api.pokemonbattle.ru/v2'
token = 'ab0dad15d1ee8cc45a3ddd1750bb9550'
headers = {'Content-Type':'application/json', 'trainer_token': token}
trainer_id = '38146'

def test_status_200():
    response = requests.get(url= f'{URL}/trainers', params= {'trainer_id': trainer_id})
    assert response.status_code == 200

def test_part_of_respopnse():
    response_get = requests.get(url=f'{URL}/trainers/{trainer_id}')
    assert response_get.json()['trainer_name'] == 'редкаяРыбка'