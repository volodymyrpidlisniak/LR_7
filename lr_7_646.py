def check_point_in_circle(x, y, xc, yc, r):
    # Обчислення квадрату відстані від точки (x, y) до центру (xc, yc)
    distance_sq = (x - xc) ** 2 + (y - yc) ** 2
    radius_sq = r ** 2

    # Порівняння дає False (0) або True (1) без використання інструкції if
    is_inside = distance_sq <= radius_sq
    return ("NO", "YES")[is_inside]


# Зчитування п'яти дійсних чисел з окремих рядків
x = float(input("Введіть координату x: "))
y = float(input("Введіть координату y: "))
xc = float(input("Введіть координату центру xc: "))
yc = float(input("Введіть координату центру yc: "))
r = float(input("Введіть радіус кола r: "))

# Викликання функції та виводимо результат (YES або NO)
result = check_point_in_circle(x, y, xc, yc, r)
print(result)