# 🐍 Snake Game (Python - Turtle Graphics)

A classic Snake Game implemented in Python using the **Turtle** graphics library.  
The game consists of four main files:

- **`main.py`** – Entry point of the game, handles overall execution and event listening.
- **`snake.py`** – Handles snake creation, movement, and growth logic.
- **`food.py`** – Generates food at random positions, changes position after being eaten.
- **`score.py`** – Tracks and displays the player's current score.

---

## 🎯 How to Play
- Use **Arrow Keys** (⬆️⬇️➡️⬅️) to control the snake.
- Eat the food to grow longer and increase your score.
- Avoid colliding with the walls or your own tail.

---

## 📂 Project Structure


---

## 🛠️ How It Works

1. **`main.py`**
   - Creates the game window.
   - Initializes the snake, food, and scoreboard.
   - Listens for keypresses and updates the game frame-by-frame.

2. **`snake.py`**
   - Manages the snake’s body segments.
   - Moves forward in the current direction.
   - Adds a new segment when food is eaten.

3. **`food.py`**
   - Places food randomly within the game boundary.
   - Moves to a new position every time the snake eats it.

4. **`score.py`**
   - Keeps track of the current score.
   - Displays score at the top of the screen.
   - Can be extended to show a high score.

---

## ▶️ How to Run

1. Make sure you have **Python 3.x** installed.
2. Install Turtle if not already available (Turtle comes pre-installed with Python on most systems).
3. Download all files into the same folder.
4. Open terminal in that folder and run:
   ```bash
   python main.py
🚀 Future Enhancements
Add high score persistence.

Add game over and restart functionality.

Add levels and speed increase.

Add background music and sound effects.

