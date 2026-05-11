import turtle

def koch_curve(t, order, size):
    """Рекурсивна функція для малювання однієї сторони сніжинки Коха."""
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_snowflake(order, size=300):
    """Функція для налаштування полотна та малювання повної сніжинки."""
    window = turtle.Screen()
    window.bgcolor("white")
    window.title(f"Сніжинка Коха (Рівень: {order})")
    
    t = turtle.Turtle()
    t.speed(0) # Максимальна швидкість малювання
    
    # Позиціонування turtle, щоб сніжинка була по центру
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()
    
    # Сніжинка Коха складається з трьох кривих Коха, поєднаних у трикутник
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)
        
    window.mainloop()

if __name__ == "__main__":
    try:
        level = int(input("Введіть рівень рекурсії для сніжинки Коха (наприклад, 3 або 4): "))
        draw_koch_snowflake(level)
    except ValueError:
        print("Будь ласка, введіть коректне ціле число.")