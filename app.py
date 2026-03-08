import json
import os

folder_name = ""
file_name = "data.json"
file_path = os.path.join(folder_name, file_name)

emotions = []

def make():
    note = input("Напишите текст записи")
    emotions.append(note)

def delete():
    note = int(input("Введите номер записи, которую вы хотели бы удалить:"))
    if note <= len(emotions):
        emotions.pop(note-1)
    else:
        print("Записи с таким номером нет!")

while True:
    print("--REDLINE_EMOD \n --Действия:\n --1.Добавить запись \n --2.Удалить запись \n --Список: \n")
    for i, note in enumerate(emotions, 1):
        print(f"{i}. {note}")

    act_num = int(input("Введите номер действия:"))

    if act_num == 1:
        make()
    else:
        delete()

