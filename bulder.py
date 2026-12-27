import json

def conf():
    user_pass = input("Введите пароль: ")
    title_text = input("Введите титульный текст: ")
    boody_text = input("Введите тело текста: ")
    href = input("Введите ссылку на картинку: ")
    musik = input("Введите имя файла музыки с расширением: ")

    data = {
        "pass": user_pass,
        "title": title_text,
        "text": boody_text,
        "href": href,
        "musik": musik
    }

    with open('conf.json', 'w') as g: 
        json.dump(data, g, indent=4)  # Записываем данные в JSON-формат с отступами

    return user_pass, title_text, boody_text, href, musik

if __name__ == '__main__':
    conf()
