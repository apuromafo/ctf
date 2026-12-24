# 🎄 TryHackMe — Merry Christmas, Ya Filthy Animal (Día 24 - AoC 2026)

<p align="center">
  <img src="https://img.shields.io/badge/TryHackMe-Advent%20of%20Cyber%202026-red?style=for-the-badge&logo=tryhackme" alt="TryHackMe Advent of Cyber 2026" />
  <img src="https://img.shields.io/badge/Día-24-blue?style=for-the-badge" alt="Día 24" />
  <img src="https://img.shields.io/badge/Estado-Completada-brightgreen?style=for-the-badge" alt="Completada" />
</p>

<p align="center">
  <img src="./024 dia 24 - Merry Christmas, Ya Filthy Animal.png" alt="TryHackMe Día 24 Merry Christmas Ya Filthy Animal" width="200" />
</p>

**Plataforma:** TryHackMe  
**Evento:** Advent of Cyber 2026  
**Día:** 24 — 24 de diciembre de 2026  
**Sala:** Merry Christmas, Ya Filthy Animal  
**URL:** https://tryhackme.com/room/finalstand-aoc2026-3bt1fjyqaz  
**Código de sala:** `finalstand-aoc2026-3bt1fjyqaz`  
**Room ID:** `6afb026b26a7ced7912d914e`  
**Slug:** `day24merrychristmasyafilthyanimal`  
**Creadores:** tryhackme, Maxablancas  
**Dificultad:** Easy  
**Tiempo estimado:** 30 minutos  
**Categoría:** Reto final / Static Site  
**Estado:** ✅ Completada  
**Flag final:** `THM{A0C_2026_C0mpl3t3}`

---

| Detalle | Valor |
|---|---|
| Dificultad | Easy |
| Tipo | Challenge (Static Site) |
| Slug | `day24merrychristmasyafilthyanimal` |
| Link | [TryHackMe](https://tryhackme.com/room/finalstand-aoc2026-3bt1fjyqaz) |
| Sección | Advent of Cyber Tryhackme |
| Fuente | Texto oficial THM + anotaciones propias |
| Componentes | Reto final "The Final Stand" — 4 niveles (semanas 1-4) |
| Impacto | Día 24 del AoC 2026: derrotar a Techo y completar el Advent of Cyber 2026 |
| Room ID | `6afb026b26a7ced7912d914e` |
| Video oficial | https://www.youtube.com/watch?v=dJupi9AoQ3Q |

---

## 📌 1. Introducción

Día 24 del calendario Advent of Cyber 2026, titulado **«Merry Christmas, Ya Filthy Animal»**. Es el reto final del calendario de este año.

Según la descripción oficial: *"Team up with Echo and use all you've learned this month to defeat Techo once and for all!"*

La sala es un static site llamado **"The Final Stand"**. McSkidy y Echo tienen a Techo acorralado, pero él tiene cuatro rutas de escape de la red eléctrica. McSkidy necesita bloquear cada una antes de que se escape. Cada ruta de escape es un nivel, y cada nivel repasa lo aprendido en una semana del Advent of Cyber:

- **Level 1:** Semana 1
- **Level 2:** Semana 2
- **Level 3:** Semana 3
- **Level 4:** Semana 4

**Cómo jugar:**

- **Aim and fire:** Mueve el ratón para apuntar y haz clic para lanzar la bola al campo de pasadores. La línea punteada muestra hacia dónde irá la bola.
- **Clear the board:** Los pasadores que la bola golpea se iluminan y desaparecen cuando la bola sale de la pantalla. Limpia todos los pasadores para bloquear la ruta de escape y pasar al siguiente nivel.
- **Question shots:** Cada segundo disparo es una pregunta. Tres pasadores están etiquetados como **A**, **B** y **C**, y los demás pasadores se vuelven transparentes para poder disparar a través de ellos. Responde golpeando el pasador que crees correcto. Puedes hacer rebotar la bola en las paredes para alcanzarlo.
- **Get it right:** Una respuesta correcta hace explotar ese pasador y los pasadores de alrededor, que es la forma más rápida de limpiar el tablero. Si fallas, verás la respuesta correcta, así que lo sabrás para la próxima vez.
- **Out of balls:** Responde una pregunta adicional correctamente para ganar otra bola. No hay game over, sigue hasta que Techo no tenga más a dónde huir.

> **Nota:** Las preguntas de esta sala son aleatorias, así que el video de la guía no seguirá tu orden exacto de preguntas. Úsalo como referencia del enfoque, no como una guía paso a paso.

---

## 🎯 2. Objetivos de aprendizaje

Al completar esta sala, se practican los conceptos de las cuatro semanas del Advent of Cyber 2026, integrando todo lo aprendido durante el mes en un reto final interactivo.

---

## 🏁 3. Resolución — Task por task

### Task 1: The Final Stand

**Pregunta:** Defeat Techo and save Wareville! Once you do, you'll get a flag. Enter it here to finish AoC 2026!

**Respuesta:** `THM{A0C_2026_C0mpl3t3}`

**Explicación:** Tras completar los cuatro niveles del static site "The Final Stand" (bloqueando las cuatro rutas de escape de Techo), se obtiene la flag final del Advent of Cyber 2026.

| # | Pregunta | Respuesta |
|---|---|---|
| 1 | Defeat Techo and save Wareville! Once you do, you'll get a flag. Enter it here to finish AoC 2026! | `THM{A0C_2026_C0mpl3t3}` |

---

## 🔧 4. Metodología

1. Acceder a la sala **Merry Christmas, Ya Filthy Animal** en TryHackMe.
2. Hacer clic en el botón **View Site** para abrir el static site "The Final Stand".
3. Jugar los 4 niveles, cada uno revisando una semana del Advent of Cyber 2026.
4. Responder las preguntas de los pasadores A, B y C en cada nivel.
5. Bloquear las 4 rutas de escape de Techo.
6. Obtener la flag final: `THM{A0C_2026_C0mpl3t3}`.

**Learning chain:** Nivel 1 (Semana 1) -> Nivel 2 (Semana 2) -> Nivel 3 (Semana 3) -> Nivel 4 (Semana 4) -> Derrota a Techo -> Flag final

**Lección:** *El Advent of Cyber 2026 culmina con un reto final interactivo que integra todos los conceptos aprendidos durante las cuatro semanas. La colaboración entre McSkidy, Echo y el jugador permite derrotar a Techo y completar el calendario.*

**MITRE ATT&CK:**

- T1566 - Phishing (conceptos de la Semana 1)
- T1190 - Exploit Public-Facing Application (conceptos de la Semana 2)
- T1078 - Valid Accounts (conceptos de la Semana 3)
- T1059 - Command and Scripting Interpreter (conceptos de la Semana 4)

---

## 🧰 5. Herramientas y tecnologías

| Herramienta / Servicio | Propósito |
|---|---|
| TryHackMe | Plataforma de laboratorio y sala del reto |
| Static Site "The Final Stand" | Reto final interactivo tipo juego |
| YouTube | Video oficial de la guía del Día 24 |
| Navegador web | Acceso al static site y a la sala |

---

## 📚 6. Conclusiones clave

- El Día 24 es el reto final del Advent of Cyber 2026.
- La sala es un static site con 4 niveles, cada uno repaso de una semana del evento.
- Las preguntas son aleatorias, por lo que el video guía es solo referencia.
- No hay game over; se puede seguir jugando hasta derrotar a Techo.
- La flag final es `THM{A0C_2026_C0mpl3t3}`.

---

## 🏆 7. Resumen de completado

| Ítem | Resultado |
|---|---|
| Sala de TryHackMe | Merry Christmas, Ya Filthy Animal |
| Día de Advent of Cyber | 24 |
| Estado | ✅ Completada |
| Flag final | `THM{A0C_2026_C0mpl3t3}` |
| Niveles del reto | 4 / 4 (Semanas 1-4) |
| Código de sala | `finalstand-aoc2026-3bt1fjyqaz` |
| Tiempo estimado | 30 min |

---

## ⚠️ 8. Descargo de Responsabilidad (Disclaimer)

Este contenido se presenta exclusivamente con fines académicos y educativos.

**Sin Afiliación:** Este espacio no posee ninguna alianza, asociación, patrocinio ni vinculación oficial con TryHackMe.

**Veracidad de los Datos:** La información aquí contenida tiene un propósito ilustrativo y formativo. Los datos, políticas, precios o características de los servicios mencionados pueden variar y no son decididos por TryHackMe en este contexto.

**Referencia Oficial:** Para obtener información precisa, oficial y actualizada, se recomienda encarecidamente visitar el sitio web oficial de TryHackMe (https://tryhackme.com).

**Uso Ético:** No fomentamos ni nos responsabilizamos por el uso indebido de esta información fuera de fines educativos o profesionales legítimos.

---

<p align="center">
  <b>Sigue aprendiendo. Sigue investigando. Sigue asegurando. 🔐</b>
</p>

<p align="center">
  #TryHackMe #AdventOfCyber2026 #CiberSeguridad #Día24 #MerryChristmas #TryHackMeRoom #Writeup #TheFinalStand
</p>
