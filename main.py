import random
from tkinter import *
import pandas as pd

BACKGROUND_COLOR = "#B1DDC6"

try:
    data = pd.read_csv("data/words_to_learn.csv")
except FileNotFoundError:  # premier lancement
    data = pd.read_csv("data/french_words.csv")

words = data.to_dict(orient="records")
current_card = {}
flip_timer = None


def next_card():
    global current_card, flip_timer
    if flip_timer is not None:
        window.after_cancel(flip_timer)  # annule l'ancien minuteur
    if not words:
        canvas.itemconfig(card_background, image=card_front_img)
        canvas.itemconfig(card_title, text="Bravo !", fill="black")
        canvas.itemconfig(card_word, text="Terminé", fill="black")
        button_wrong.config(state="disabled")
        button_right.config(state="disabled")
        return

    current_card = random.choice(words)
    canvas.itemconfig(card_background, image=card_front_img)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    # noinspection PyTypeChecker
    flip_timer = window.after(3000, flip_card)


def flip_card():
    canvas.itemconfig(card_background, image=card_back_img)
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")

def is_known():
    words.remove(current_card)
    pd.DataFrame(words, columns=["French", "English"]).to_csv(
        "data/words_to_learn.csv", index=False
    )
    next_card()

# ---------------------------- INTERFACE ------------------------------- #
window = Tk()
window.title("Flash Card")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

# Carte
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_front_img = PhotoImage(file="images/card_front.png")
card_back_img = PhotoImage(file="images/card_back.png")
card_background = canvas.create_image(400, 263, image=card_front_img)
card_title = canvas.create_text(400, 150, text="", font=("Arial", 40, "italic"))
card_word = canvas.create_text(400, 263, text="", font=("Arial", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

# Boutons
wrong_image = PhotoImage(file="images/wrong.png")
button_wrong = Button(image=wrong_image, highlightthickness=0, bd=0, command=next_card)
button_wrong.grid(row=1, column=0)

right_image = PhotoImage(file="images/right.png")
button_right = Button(image=right_image, highlightthickness=0, bd=0, command=is_known)
button_right.grid(row=1, column=1)

next_card()
window.mainloop()