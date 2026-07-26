def get_non_empty_string(prompt: str) -> str:
    while True:
        value = input(prompt).strip()

        if value != "":
            return value

        print("خطأ: لا يمكن ترك السطر فارغ.")

def get_positive_float(prompt: str) -> float:
    while True:
        value = input(prompt)

        try:
            number = float(value)

            if number > 0:
                return number

            print("خطأ: السعر يجب أن يكون أكبر من الصفر.")

        except ValueError:
            print("خطأ: الرجاء إدخال رقم عشري صحيح.")


def get_positive_int(prompt: str) -> int:
    while True:
        value = input(prompt)

        try:
            number = int(value)

            if number >= 0:
                return number

            print("خطأ: يجب أن تكون الكمية صفر أو أكبر.")

        except ValueError:
            print("خطأ: الرجاء إدخال رقم صحيح.")


import os
import sys

def clear_screen() -> None:
    if sys.platform.startswith("win"):
        os.system("cls")
    else:
        os.system("clear")
