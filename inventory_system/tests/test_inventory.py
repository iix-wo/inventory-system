import unittest
import sys
import os

# إضافة المجلد الرئيسي للمشروع حتى يتمكن الملف من استيراد الكلاسات بسهولة
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import Product, DigitalProduct, Inventory


class TestInventorySystem(unittest.TestCase):

    def setUp(self):
        """تجهيز بيئة الاختبار قبل كل دالة (تنفذ تلقائياً قبل كل test)"""
        self.inventory = Inventory()
        self.p1 = Product("101", "تيشيرت", 150.0, 10)
        self.p2 = DigitalProduct("102", "كتاب برمجة", 50.0, "https://example.com/book")

    # 1. اختبار إضافة منتج عادي ورقمي
    def test_add_product_success(self):
        self.inventory.add_product(self.p1)
        self.inventory.add_product(self.p2)
        
        all_products = self.inventory.get_all_products()
        self.assertEqual(len(all_products), 2)
        self.assertEqual(self.inventory.get_product("101").name, "تيشيرت")

    # 2. اختبار منع إضافة منتج بمعرف (ID) مكرر
    def test_add_duplicate_product_id(self):
        self.inventory.add_product(self.p1)
        with self.assertRaises(KeyError):
            self.inventory.add_product(self.p1)

    # 3. اختبار بيع منتج بنجاح وتحديث الكمية
    def test_sell_product_success(self):
        self.inventory.add_product(self.p1)
        self.inventory.sell_product("101", 4)
        
        updated_product = self.inventory.get_product("101")
        self.assertEqual(updated_product.quantity, 6)

    # 4. اختبار محاولة بيع كمية أكثر من المتوفر بالمتجر
    def test_sell_product_insufficient_stock(self):
        self.inventory.add_product(self.p1)
        with self.assertRaises(ValueError):
            self.inventory.sell_product("101", 15)

    # 5. اختبار محاولة بيع منتج غير موجود بالمخزون
    def test_sell_non_existent_product(self):
        with self.assertRaises(KeyError):
            self.inventory.sell_product("999", 1)

    # 6. اختبار بيع منتج رقمي (يجب ألا يرمي خطأ ولا يغير الكمية)
    def test_sell_digital_product(self):
        self.inventory.add_product(self.p2)
        self.inventory.sell_product("102", 5)  # المنتجات الرقمية تتجاوز فحص الكمية
        self.assertEqual(self.p2.quantity, 0)


if __name__ == "__main__":
    unittest.main()