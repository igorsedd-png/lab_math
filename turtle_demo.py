# -*- coding: utf-8 -*-
import math
import turtle

def my_cos(a):
    """Косинус через синус: cos(a) = sqrt(1 - sin(a)^2)"""
    return math.sqrt(1 - math.sin(a) ** 2)

# Проверка тождества sin^2 + cos^2 = 1
print("угол      sin^2      cos^2     сумма")
for a in [0, math.pi / 6, math.pi / 4, math.pi / 3, math.pi / 2]:
    s = math.sin(a)
    c = my_cos(a)
    print(f"{a:6.3f}   {s**2:8.6f}   {c**2:8.6f}   {s**2 + c**2:.6f}")

t = turtle.Turtle()
t.speed(0)
screen = turtle.Screen()
screen.title("Треугольник и синус")
screen.setup(width=700, height=600)

R = 250          # гипотенуза
a = math.pi / 4  # угол (можно поменять: pi/6, pi/3 ...)

cos_len = R * math.cos(a)   # горизонтальный катет
sin_len = R * math.sin(a)   # вертикальный катет

# Центрируем треугольник в окне
ox = -cos_len / 2
oy = -sin_len / 2

# Треугольник
t.pencolor("blue")
t.fillcolor("lightblue")
t.penup(); t.goto(ox, oy)
t.pendown()
t.begin_fill()
t.goto(ox + cos_len, oy)      # катет cos(a)
t.goto(ox + cos_len, oy + sin_len)  # катет sin(a)
t.goto(ox, oy)                # гипотенуза
t.end_fill()

# Подписи
t.penup(); t.pencolor("black")
t.goto(ox + cos_len / 2 - 30, oy - 25); t.write("cos(a)", font=("Arial", 12))
t.goto(ox + cos_len + 10, oy + sin_len / 2); t.write("sin(a)", font=("Arial", 12))
t.goto(ox - 40, oy + sin_len + 5); t.write("R", font=("Arial", 12))
t.goto(ox + 30, oy + 15); t.write("a", font=("Arial", 12))

t.hideturtle()
turtle.done()
