# 🏓 Pong Game – Python Turtle Capstone Project

![Pong Game Preview](pong_preview.png)

A classic Pong arcade game recreated using **Python Turtle Graphics**, featuring paddle controls, ball movement physics, collision detection, bounce effects, and a scoring system.  
A perfect capstone project for learning OOP, game loops, and event-driven programming in Python.

---

## 📊 Project Overview
This Pong Game provides a simple yet challenging two-player arcade experience with:

- Smooth paddle controls  
- Ball movement + increasing speed  
- Wall and paddle collision logic  
- Left & right scoring  
- Real-time game loop  

The program is fully object-oriented, clean, and beginner-friendly.

---

## 🧩 Key Features

### 🔹 **Gameplay Mechanics**
- Two paddles controlled by players  
- Real-time keyboard input  
- Ball moves continuously with x/y directional logic  
- Ball bounces on walls and paddles  
- Speed increases on every paddle hit  

(Implemented in `ball.py` and `main.py`  
:contentReference[oaicite:0]{index=0} :contentReference[oaicite:1]{index=1})

---

### 📈 **Scoreboard Functionality**
- Left and right player scores displayed on screen  
- Score updates automatically when ball passes a paddle  
- Clean UI using Turtle `write()`  

(Implemented in `scoreboard.py`  
:contentReference[oaicite:2]{index=2})

---

## 🖼️ Game Preview

### **📌 Preview Screenshot**  
*(Replace with your actual screenshot or GIF)*

![Pong Preview](pong_preview.png)

---

## 📂 Project Files Included

| File | Description |
|------|-------------|
| `main.py` | Main game loop, collision checks, key bindings, screen setup. :contentReference[oaicite:3]{index=3} |
| `paddle.py` | Paddle class: movement, positioning, keyboard controls. :contentReference[oaicite:4]{index=4} |
| `ball.py` | Ball class: movement, bounce logic, speed control, reset. :contentReference[oaicite:5]{index=5} |
| `scoreboard.py` | Scoreboard display + score updating. :contentReference[oaicite:6]{index=6} |

---

## 🔧 Tools Used
- **Python 3.x**
- **Turtle Graphics**
- **OOP (Object-Oriented Programming)**
- Built-in modules:
  - `turtle`
  - `time`
  - `math`

---

## 🔢 Core Game Logic (Examples)

### Ball Movement  
```python
new_x = self.xcor() + self.x_move
new_y = self.ycor() + self.y_move
self.goto(new_x, new_y)
