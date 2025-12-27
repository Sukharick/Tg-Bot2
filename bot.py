import telebot
from logic import detect_AI
    # Инициализация бота с использованием его токена
bot = telebot.TeleBot("7572133367:AAGq2I-fUQIlP1GcujqgoxICc17DXCm_Mlo")
    
    # Обработчик команды '/start' и '/hello'
@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
        bot.reply_to(message, f'Привет! Я бот {bot.get_me().first_name}!')
    
@bot.message_handler(content_types=['photo'])
def send_photo(message):
        if not message.photo:
                bot.reply_to(message,"Извините фото не было обнаружено ")
        else:
                file_info=bot.get_file(message.photo[-1].file_id)
                file_name= file_info.file_path.split('/')[-1]
                downloaded_file = bot.download_file(file_info.file_path)
                with open(file_name,'wb') as new_file:
                        new_file.write(downloaded_file)
        name,score=detect_AI(file_name,"keras_model.h5",'labels.txt')

@bot.message_handler(func=lambda message: True)
def echo_all(message):
        bot.reply_to(message, message.text)
        
bot.polling()