import vk
import sys
import requests

from requests.exceptions import RequestException
from vk.exceptions import VKAPIError
from bs4 import BeautifulSoup


def vk_oauth_n_status_posting(string):
    access_token = ''  # введи свой вк токен
    v = '5.95'  # уже поновее есть, обнови версию
    session = vk.Session(access_token=access_token)  # Подключение к VK API
    try:
        api = vk.API(session, v=v)
        api.status.set(user_id='', text=string)  # введи сюда свой vk id
    except VKAPIError as err:
        print(f'Ошибка со стороны VK API с кодом: {err}')
        sys.exit(1)


def parsing_weather_dol_course():
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
    url_bank = 'https://finance.rambler.ru/currencies/'
    url_weather = 'https://rp5.ru/%D0%9F%D0%BE%D0%B3%D0%BE%D0%B4%D0%B0_%D' \
                  '0%B2_%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D1%8F%D1%80%D1%81%D0%BA%' \
                  'D0%B5,_%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D1%8F%D1%80%D1%81%D0%BA%D0%B8%D' \
                  '0%B9_%D0%BA%D1%80%D0%B0%D0%B9'
    try:
        response_bank = requests.get(url_bank, headers=headers, timeout=10)
        response_weather = requests.get(url_weather, headers=headers, timeout=10)
        response_bank.raise_for_status()
        response_weather.raise_for_status()
    except RequestException as err:
        print(f'Ошибка сети с кодом: {err}')
        sys.exit(1)

    soup_bank = BeautifulSoup(response_bank.text, 'html5lib')
    soup_weather = BeautifulSoup(response_weather.text, 'html5lib')
    dollar_course_table = soup_bank.find('div', class_='finance-exchange-rate__value')
    weather_value = soup_weather.find('span', class_='t_0', style='display: block;')

    if dollar_course_table and weather_value:  # проверка непустых строк
        return f'Курс доллара на сегодня: {dollar_course_table.text.strip()}, за бортом {weather_value.text.strip()}'
    else:
        print('DOM одного из сайтов изменен!')
        sys.exit(1)


def main():
    vk_oauth_n_status_posting(parsing_weather_dol_course())  # кидаем в статус вк данные (курс доллара, погоду)


if __name__ == "__main__":
    main()
