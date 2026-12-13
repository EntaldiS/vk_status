import vk
import sys
import requests

from requests.exceptions import RequestException
from vk.exceptions import VKAPIError
from bs4 import BeautifulSoup

def vk_oath_n_status_posting(string):
 access_token = '' #введи свой вк токен
 v = '5.95' #уже поновее есть, обнови версию
 session = vk.Session(access_token=access_token)  # Подключение к VK API
 try:
  api = vk.API(session, v=v)
  api.status.set(user_id = '', text = string) #введи сюда свой vk id
 except VKAPIError as err:
  print (f'Ошибка со стороны VK API с кодом: {err}')
  sys.exit(0)

def parsing_weather_dol_course():
 url_bank = 'https://finance.rambler.ru/currencies/'
 url_weather ='https://rp5.ru/%D0%9F%D0%BE%D0%B3%D0%BE%D0%B4%D0%B0_%D'\
              '0%B2_%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D1%8F%D1%80%D1%81%D0%BA%'\
              'D0%B5,_%D0%9A%D1%80%D0%B0%D1%81%D0%BD%D0%BE%D1%8F%D1%80%D1%81%D0%BA%D0%B8%D'\
              '0%B9_%D0%BA%D1%80%D0%B0%D0%B9'
 try:
  response_bank = requests.get(url_bank)
  response_weather = requests.get(url_weather)
 except RequestException as err:
  print (f'Ошибка сети с кодом: {err}')
  sys.exit(0)

 soup_bank = BeautifulSoup(response_bank.text, 'html')
 soup_weather = BeautifulSoup(response_weather.text, 'html')
 dollar_course_table = soup_bank.find('div', class_='finance-exchange-rate__value')
 weather_value = soup_weather.find('span', class_='t_0', style = 'display: block;').text

 if dollar_course_table and weather_value: # проверка непустых строк
  return 'Курс доллара на сегодня: ', dollar_course_table.text, ', за бортом ', weather_value


def main ():
 vk_oath_n_status_posting(parsing_weather_dol_course ())  # кидаем в статус вк данные (курс доллара, погоду)
if __name__ == "__main__":
 main()
