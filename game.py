import tkinter as tk
import random

def determine_winner(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    result_text.set(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result_text.set(result_text.get() + "\nIt's a tie!")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result_text.set(result_text.get() + "\nYou Win!")
    else:
        result_text.set(result_text.get() + "\nComputer Wins!")

root = tk.Tk()
root.title("Rock Paper Scissors")

tk.Label(root, text="Rock, Paper, Scissors", font=("Arial", 16, "bold")).pack(pady=10)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, font=("Arial", 12)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Rock", font=("Arial", 12), command=lambda: determine_winner("Rock")).grid(row=0, column=0, padx=15, pady=10)
tk.Button(frame, text="Paper", font=("Arial", 12), command=lambda: determine_winner("Paper")).grid(row=0, column=1, padx=15, pady=10)
tk.Button(frame, text="Scissors", font=("Arial", 12), command=lambda: determine_winner("Scissors")).grid(row=0, column=2, padx=15, pady=10)

root.mainloop()