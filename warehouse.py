# warehouse.py - простая система учета склада

# Данные склада (товар: количество)
stock = {
    "ноутбуки": 10,
    "мышки": 50,
    "клавиатуры": 30,
    "мониторы": 15
}

print("="*40)
print("  СИСТЕМА УПРАВЛЕНИЯ СКЛАДОМ")
print("="*40)

# Показать все товары
for product, quantity in stock.items():
    print(f"📦 {product}: {quantity} шт.")

# Общее количество
total = sum(stock.values())
print(f"\n📊 Всего товаров на складе: {total} шт.")

# Добавим новый товар
stock["наушники"] = 25
print(f"✅ Добавлены наушники: 25 шт.")

# Покажем обновленный список
print("\n🔄 ОБНОВЛЕННЫЙ СКЛАД:")
for product, quantity in stock.items():
    print(f"   {product}: {quantity} шт.")

print("\n🚀 Система работает успешно!")