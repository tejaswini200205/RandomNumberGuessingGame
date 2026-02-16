import tkinter as tk
import random as r

# Function to write Random Number Guessing Game
def guess_the_number():
    random_number = r.randint(0, 50)
    try:
        user_input = int(entry.get())
        if user_input < 0 or user_input > 50:
            result_label.config(text="Please enter the number between 0 and 50 only", fg="red")
        elif random_number == user_input:
            result_label.config(text="Yayyy!!! You guessed it right!", fg="green")
        else:
            result_label.config(text="Nayyy! Better luck next time", fg="orange")
    except ValueError:
        result_label.config(text="Please enter a valid number.", fg="red")

# Creating the main window
window = tk.Tk()
window.title("Random Number Guessing Game")
window.geometry("400x200")
window.config(bg="#f0f0f0")  # Light gray background for the window

# Label for instructions - Instructions to proceed further after the pop up
instruction_label = tk.Label(window, text="Enter a number between 0 and 50:", font=("Times New Roman", 12, "bold"), bg="#f0f0f0", fg="#333333")
instruction_label.pack(pady=10)

# Entry widget to input the guess
entry = tk.Entry(window, font=("Times New Roman", 12), bg="#e0e0e0", fg="#333333", borderwidth=2, relief="solid")
entry.pack(pady=10)

# Button to check the guess
check_button = tk.Button(window, text="Check Guess", command=guess_the_number, font=("Times New Roman", 12, "bold"), bg="#347deb", fg="black", relief="raised", activebackground="#347deb", activeforeground="black")
check_button.pack(pady=10)

# Label to display the result
result_label = tk.Label(window, text="", font=("Times New Roman", 12), bg="#f0f0f0", fg="#333333")
result_label.pack(pady=20)

# Start the Tkinter event loop
window.mainloop()
