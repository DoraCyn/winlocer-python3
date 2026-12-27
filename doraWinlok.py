import tkinter
import json
import requests
from PIL import Image, ImageTk
from io import BytesIO
import winsound
import threading


# Открываем JSON-файл для чтения
with open('conf.json', 'r') as g:
    data = json.load(g) 

user_pass = data['pass']
title_text = data['title']
boody_text = data['text']
href = data['href']
musik = data['musik']

color = 'black'



def play_music(musik_user):
    winsound.PlaySound(musik_user, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
    threading.Thread(target=play_music, args=(musik), daemon=True ).start()

def get_image_from_url(url):
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    return img

def display_image(img):
    img_tk = ImageTk.PhotoImage(img)
    label_image = tkinter.Label(window, image=img_tk)
    label_image.image = img_tk  # Сохраняем ссылку на изображение, чтобы предотвратить утечку памяти
    label_image.place(x=0, y=0, relwidth=1, relheight=1)  # Устанавливаем изображение на весь экран
    label_image.lower()  # Перемещаем изображение вниз списка виджетов

def check_password(input_password):
    if input_password == user_pass:
        return True
    else:
        return False

def on_button_click():
    password = entry.get()
    if check_password(password):
        window.destroy()
    else:
        label.config(text="Неверный пароль", fg="red")

def Quit():
    pass




# Настройка основного окна tkinter
window = tkinter.Tk()
play_music(musik)
window['bg'] = color


label = tkinter.Label(window, text=f"{title_text}", font=("Arial", 40),fg='red', bg=color)
label.pack()

label = tkinter.Label(window, text=f"{boody_text}", font=("Arial", 20),fg='red', bg=color)
label.pack()

entry = tkinter.Entry(window, show="*")
entry.pack()

button = tkinter.Button(window, text="Проверить пароль", command=on_button_click,fg='red', bg=color)
button.pack()

# Получаем и отображаем изображение по ссылке
image = get_image_from_url(href)
display_image(image)

window.protocol("WM_DELETE_WINDOW", Quit)
window.attributes('-fullscreen', True,'-topmost', True)
window.mainloop()