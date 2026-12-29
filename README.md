<p align="center">
<picture>
  <source media="(max-width: 600px)" srcset="./assets/portada-movil.jpg">
  <img src="./assets/portada.jpg" width="100%" alt="ILV_8411 · Grimorio escarlata. La corona de la Bruja Escarlata ante un eclipse rojo.">
</picture>
</p>

<img width="390" src="./assets/caos.svg" alt="Magia del caos">

**Wanda reescribe la realidad. Yo, el README.**

Soy **ILV_8411** y estoy aprendiendo **Python, HTML y CSS**. Me gusta cambiar un número, recargar la página y descubrir que acabo de mandar el menú a otra dimensión.

Quiero aprender a automatizar tareas, darles personalidad a los bots de Discord y descubrir por qué el menú de algunos videojuegos ya te mete en su mundo antes de pulsar *Jugar*.

<details>
<summary>English · About me</summary>

**Wanda rewrites reality. I rewrite the README.**

I’m **ILV_8411**, learning Python, HTML and CSS. I love changing one number, refreshing the page and discovering I’ve sent the menu to another dimension.

I want to automate repetitive tasks, give Discord bots a little personality and figure out how some games pull you into their world before you even hit *Play*.

The diagram below turns my handle into a sigil. Eight petals, four orbits, one continuous stroke, one full turn. Open the Python section to draw it yourself.

</details>

<a name="laboratorio"></a>

<img width="390" src="./assets/firma.svg" alt="El sello de mi alias">

Las cuatro cifras de `ILV_8411` son instrucciones. Si las sigues con un lápiz, obtienes mi firma.

<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/sello-8411-movil.svg#still">
  <source media="(max-width: 600px)" srcset="./assets/sello-8411-movil.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/sello-8411.svg#still">
  <img src="./assets/sello-8411.svg" width="100%" alt="Sello 8411. Ocho pétalos entrelazados, cuatro órbitas concéntricas, un solo trazo y una vuelta completa.">
</picture>
</p>

<details>
<summary><strong>Python</strong> · Dibujar el sello</summary>

Guarda [sello.py](https://github.com/ILV8411/ILV8411/blob/main/sello.py) y ejecútalo con `python sello.py` en un equipo con Python y Tk. Primero aparecen las cuatro guías. Después, el lápiz dibuja los ocho círculos sin levantarse del papel.

```python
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
```

Cambia `petalos` a `5` o a `13`. El lápiz sigue dando una vuelta completa. Lo que cambia es cuánto gira después de cada círculo.

</details>

<details>
<summary><strong>HTML + CSS</strong> · Detener el tiempo</summary>

El dibujo es un [SVG](https://github.com/ILV8411/ILV8411/blob/main/assets/sello-8411.svg). Las estrellas tardan 56 segundos en dar una vuelta. Si prefieres menos movimiento, se queda quieta.

```css
@keyframes roll {
  to { transform: rotate(360deg) }
}

.orbit {
  animation: roll 56s
    linear infinite;
}

@media (prefers-reduced-motion) {
  .orbit { animation: none }
}
```

En el [código del perfil](https://github.com/ILV8411/ILV8411/blob/main/README.md), la etiqueta `<picture>` elige otra composición para pantallas pequeñas. Mismo hechizo, menos espacio.

</details>

<details>
<summary><strong>Archivo secreto</strong> · El guardián</summary>

En mi portada anterior, Wanda podía alterar la realidad. Al perro le bastaba con mirar a cámara para robarle la escena.

[Ver la portada animada](https://raw.githubusercontent.com/ILV8411/ILV8411/main/assets/eclipse-banner-hechizo.gif) · [Historial del perfil](https://github.com/ILV8411/ILV8411/commits/main/)

</details>

<img src="./assets/hilo.png" width="100%" alt="Dos manos entrelazan un hilo escarlata alrededor de una estrella.">

<p align="center"><strong>¿Qué tarea te gustaría automatizar?</strong><br>
Te leo por aquí.</p>

<p align="center">
  <a href="https://github.com/ILV8411/ILV8411/issues/1"><img src="./assets/visitas.svg" width="158" alt="Libro de visitas"></a> &nbsp;
  <a href="https://discord.com/users/1071858457747148890"><img src="./assets/discord.svg" width="98" alt="Discord"></a>
</p>
