"""Dibuja la firma de ILV_8411 con la biblioteca estándar de Python."""

import turtle as t

t.bgcolor("#f5dfc2")
t.hideturtle()
t.speed(0)
t.color("#281210")

for r in (55, 98, 148, 177):
    t.penup()
    t.goto(0, -r)
    t.pendown()
    t.circle(r)

t.penup()
t.home()
t.pendown()
t.color("#b1191b")
t.width(3)
t.speed(6)

petalos = 8
for _ in range(petalos):
    t.circle(68)
    t.left(360 / petalos)

t.done()
