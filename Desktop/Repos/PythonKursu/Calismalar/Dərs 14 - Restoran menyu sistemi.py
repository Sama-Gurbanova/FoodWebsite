"""
Restoranın menyusunu idarə edən sinif yaradın. Siz yeməkləri əlavə edib silə bilərsiniz və bütün menyunu göstərə bilərsiniz.

Tapşırıqın detalları:
RestaurantMenu adlı sinif yaradın.Sinifdə menyu dictionary'si saxlayın.Aşağıdakı metodları yaradın:
add_meal(name, price): Yeni yemək qiyməti ilə qiyməti əlavə edir.
delete_meal(name): Menyudan yeməyi silir.
show_price(): Bütün menyunu çap edir.
get_price(): Verilən yeməyin qiymətini qaytarır
Bir neçə restoranlar yaradıb üzərində əməliyyatlar edin.
İstərsəniz, özünüzdən əlavə funksionallıqlar da yaza bilərsiniz.
"""

class RestaurantMenu:
    def __init__(self, name):
        self.name = name
        self.menu = {}

    def add_meal(self, name, price):
        self.menu[name] = price
        print(f"{name} əlavə edildi.")

    def delete_meal(self, name):
        if name in self.menu:
            self.menu.pop(name)
            print(f"{name} silindi.")
        else:
            print("Yoxdur.")

    def show_price(self):
        print(f"\n{self.name} menyu:")
        for name, price in self.menu.items():
            print(f"{name} - {price}")

    def get_price(self, name):
        return self.menu.get(f"{name}, Menyuda yoxdur.")




restaurant1 = RestaurantMenu("Marxal")
restaurant2 = RestaurantMenu("Riviera")
restaurant3 = RestaurantMenu("Qala")

restaurant1.add_meal("Burger", 10)
restaurant1.add_meal("Pizza", 15)
restaurant1.add_meal("Kabab", 20)

restaurant2.add_meal("Pizza", 18)
restaurant2.add_meal("Kabab", 14)
restaurant2.add_meal("Dönər", 5)
restaurant2.add_meal("Ayran", 2)

restaurant3.add_meal("Pizza", 20)
restaurant3.add_meal("Kabab", 16)

restaurant1.get_price("Pizza")
restaurant2.get_price("Kabab")

restaurant2.delete_meal("Kabab")
restaurant2.delete_meal("Ayran")


restaurant1.show_price()
restaurant2.show_price()
restaurant3.show_price()
