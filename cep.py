import requests
cep = '01001000'

resultado = requests.get('https://cep.awesomeapi.com.br/json/{}'.format(cep))
print(resultado.json())