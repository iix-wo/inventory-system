from models import Product, DigitalProduct, Inventory
from storage import load_inventory, save_inventory
from utils import (
    get_non_empty_string,
    get_positive_float,
    get_positive_int,
    clear_screen
)

def print_menu() -> None:
    print("=== نظام إدارة المخزون ===")
    print("1. إضافة منتج عادي")
    print("2. إضافة منتج رقمي")
    print("3. عرض جميع المنتجات")
    print("4. بيع منتج")
    print("5. حفظ وخروج")

def add_normal_product(inventory: Inventory) -> None:
    clear_screen()
    print("إضافة منتج عادي")

    product_id = get_non_empty_string("معرف المنتج: ")
    name = get_non_empty_string("اسم المنتج: ")
    price = get_positive_float("السعر: ")
    quantity = get_positive_int("الكمية: ")

    p = Product(product_id, name, price, quantity)

    try:
        inventory.add_product(p)
        print("✔ تمت إضافة المنتج بنجاح.")
    except KeyError:
        print("✖ خطأ: هذا المعرف موجود مسبقاً.")


def add_digital_product(inventory: Inventory) -> None:
    clear_screen()
    print("إضافة منتج رقمي")

    product_id = get_non_empty_string("معرف المنتج: ")
    name = get_non_empty_string("اسم المنتج: ")
    price = get_positive_float("السعر: ")
    download_link = get_non_empty_string("رابط التحميل: ")

    p = DigitalProduct(product_id, name, price, download_link)

    try:
        inventory.add_product(p)
        print("✔ تمت إضافة المنتج الرقمي بنجاح.")
    except KeyError:
        print("✖ خطأ: هذا المعرف موجود مسبقاً.")


def show_products(inventory: Inventory) -> None:
    clear_screen()
    products = inventory.get_all_products()

    if not products:
        print("⚠ المخزون فارغ.")
        return

    print("=== قائمة المنتجات ===")
    for p in products:
        print(p)


def sell_product(inventory: Inventory) -> None:
    clear_screen()
    print("بيع منتج")

    product_id = get_non_empty_string("معرف المنتج: ")
    quantity = get_positive_int("الكمية المباعة: ")

    try:
        inventory.sell_product(product_id, quantity)
        print("✔ تمت عملية البيع بنجاح.")
    except KeyError:
        print("✖ خطأ: المنتج غير موجود.")
    except ValueError:
        print("✖ خطأ: الكمية غير كافية.")


def main() -> None:
    inventory = load_inventory()   # التحميل التلقائي

    while True:
        clear_screen()
        print_menu()
        choice = get_positive_int("اختر خياراً: ")

        if choice == 1:
            add_normal_product(inventory)
            input("\nاضغط Enter للمتابعة...")
        elif choice == 2:
            add_digital_product(inventory)
            input("\nاضغط Enter للمتابعة...")
        elif choice == 3:
            show_products(inventory)
            input("\nاضغط Enter للمتابعة...")
        elif choice == 4:
            sell_product(inventory)
            input("\nاضغط Enter للمتابعة...")
        elif choice == 5:
            save_inventory(inventory)
            print("✔ تم الحفظ. إلى اللقاء.")
            break
        else:
            print("✖ خيار غير صحيح.")
            input("\nاضغط Enter للمتابعة...")


if __name__ == "__main__":
    main()
