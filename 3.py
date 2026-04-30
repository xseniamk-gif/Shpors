import requests

# URL API сервера
url = 'http://127.0.0.1:8080'

# Отправляем GET запрос
response = requests.get(url)
lis = []
sett = set()
sr = []
# Проверяем успешность запроса (статус код 200)
if response.status_code == 200:
    # Парсим JSON в словарь Python
    data = response.json()
    for i, el in enumerate(data, 1):
        proiz = len(el['alpha']) * len(el['beta'])
        lis.append([i, proiz])
        sr.append(sum(el['alpha']) / len(el['alpha']) - sum(el['beta']) / len(el['beta']))
        sett.add(min(el['alpha']))
        sett.add(min(el['beta']))
    lis = sorted(lis, key=lambda x: [-x[1], x[0]])
    print(lis[0][0])
    print(sorted(list(sett), reverse=True))
    for el in sr:
        if abs(el) >= 10.5:
            sr.remove(el)
    print(len(sr))


else:
    print(f'Ошибка: {response.status_code}')
    