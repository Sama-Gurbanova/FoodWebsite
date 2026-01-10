# Restoran Menyu Sistemi

Restoranların menyularını idarə etmək üçün Python sinifi.

## Təsvir

Bu layihə `RestaurantMenu` sinifindən istifadə edərək restoran menyularını idarə etməyə imkan verir.

## Funksionallıq

- Yemək əlavə etmək (`add_meal`)
- Yemək silmək (`delete_meal`)
- Menyunu göstərmək (`show_price`)
- Yeməyin qiymətini almaq (`get_price`)

## İstifadə

```python
from restaurant_menu import RestaurantMenu

restaurant = RestaurantMenu("Restoran Adı")
restaurant.add_meal("Pizza", 15)
restaurant.show_price()
```

## Fayllar

- `Dərs 14 - Restoran menyu sistemi.py` - Əsas proqram faylı

