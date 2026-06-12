import requests
data = '2013-03-12'

resultado = requests.get('https://api.nasa.gov/planetary/apod?api_key=1ZoAIosng9t1bPCyG8uXWDejAjrpYEiJ330G3L4t&date={}'.format(data))
print(resultado.status_code)
print(resultado.json())