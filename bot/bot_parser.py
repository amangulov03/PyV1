import telebot 
from bs4 import BeautifulSoup as bs
import requests 


bot = telebot.TeleBot('7781193818:AAGSEWyxJPZMt3nww5AotIf-LwR9nq4hHlE')

keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
btn1 = telebot.types.KeyboardButton('Ноутбуки')
btn2 = telebot.types.KeyboardButton('Телефон') 
keyboard.add(btn1, btn2)



@bot.message_handler(commands= ['start'])
def start_message(message):
    message2 = bot.send_message(message.chat.id, 'Привет, я могу спарсить страницу Kivano.kg', reply_markup=keyboard)
    bot.register_next_step_handler(message2, handler)

def handler(message):
    if message.text.lower() == 'телефон':
        parsing_telephone('https://www.kivano.kg/mobilnye-telefony', message)
    elif message.text.lower() == 'ноутбуки':
        parsing_laptop('https://www.kivano.kg/noutbuki-i-kompyutery', message)
    else:
        bot.send_message(message.chat.id, 'Нажми на кнопку', reply_markup=keyboard)

def parsing_telephone(url, message):
    html = requests.get(url).text
    print(html)
    soup = bs(html, 'lxml')
    telephones = soup.find_all('div', class_ = 'item product_listbox oh')
    for telephone in telephones:
        link = 'https://www.kivano.kg' + telephone.find('a').get('href')
        title = telephone.find('img').get('alt')
        bot.send_message(message.chat.id, f'Телефон - {title} \n Ссылка - {link}')

def parsing_laptop(url, message):
    html = requests.get(url).text
    soup = bs(html, 'lxml')
    laptops = soup.find_all('div', class_="item product_listbox oh")
    for laptop in laptops:
        link = 'https://www.kivano.kg' + laptop.find('a').get('href')
        title = laptop.find('img').get('alt')
        bot.send_message(message.chat.id, f'Ноутбук - {title} \n Ссылка - {link}')


@bot.message_handler(commands=['privet'])
def privet(message):
    privet1 = bot.send_message(message.chat.id, f'Привет {message.from_user.first_name}', reply_markup=keyboard)
    bot.register_next_step_handler(privet1, handler)




bot.polling(non_stop=True)
