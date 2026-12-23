
import tkinter as tk
from tkinter import messagebox
import sqlite3


# Database Connection
connection = sqlite3.connect("tic_tac_toe.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS game_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player_x TEXT,
    player_o TEXT,
    winner TEXT,
    game_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

connection.commit()


# Main Window
root = tk.Tk()
root.title("Tic Tac Toe Game")
root.geometry("400x700")
root.resizable(False, False)


# Colours
bg_color = "#17152B"
button_color = "#40385F"
purple = "#A78BFA"
pink = "#F9A8D4"
white = "#FFFFFF"

root.config(bg=bg_color)


# Game Variables
current_player = "X"
buttons = []
game_over = False


# Check Winner
def check_winner():

    # Check Rows
    for i in range(3):

        if (buttons[i][0]["text"] ==
            buttons[i][1]["text"] ==
            buttons[i][2]["text"] != ""):

            return buttons[i][0]["text"]

    # Check Columns
    for i in range(3):

        if (buttons[0][i]["text"] ==
            buttons[1][i]["text"] ==
            buttons[2][i]["text"] != ""):

            return buttons[0][i]["text"]

    # Check Diagonal 1
    if (buttons[0][0]["text"] ==
        buttons[1][1]["text"] ==
        buttons[2][2]["text"] != ""):

        return buttons[0][0]["text"]

    # Check Diagonal 2
    if (buttons[0][2]["text"] ==
        buttons[1][1]["text"] ==
        buttons[2][0]["text"] != ""):

        return buttons[0][2]["text"]

    return None


# Save Result in Database
def save_result(winner):

    global game_over

    if game_over:
        return

    game_over = True

    player_x = entry_x.get().strip()
    player_o = entry_o.get().strip()

    cursor.execute(
        """INSERT INTO game_results
        (player_x, player_o, winner)
        VALUES (?, ?, ?)""",
        (player_x, player_o, winner)
    )

    connection.commit()


# Show Game History
def show_history():

    history_window = tk.Toplevel(root)
    history_window.title("Game History")
    history_window.geometry("450x450")
    history_window.config(bg=bg_color)

    title = tk.Label(
        history_window,
        text="GAME HISTORY",
        font=("Arial", 20, "bold"),
        bg=bg_color,
        fg=purple
    )

    title.pack(pady=15)

    # Get Records from Database
    cursor.execute(
        """SELECT player_x, player_o, winner, game_date
        FROM game_results
        ORDER BY id DESC"""
    )

    records = cursor.fetchall()

    if len(records) == 0:

        message = tk.Label(
            history_window,
            text="No game records found!",
            bg=bg_color,
            fg=white,
            font=("Arial", 12)
        )

        message.pack(pady=20)

    else:

        for record in records:

            player_x, player_o, winner, game_date = record

            result = tk.Label(
                history_window,
                text=(
                    "X: " + player_x +
                    " | O: " + player_o +
                    "\nWinner: " + winner +
                    "\nDate: " + game_date
                ),
                bg=button_color,
                fg=white,
                font=("Arial", 10),
                padx=10,
                pady=8
            )

            result.pack(fill="x", padx=15, pady=5)

    # Clear History Function
    def clear_history():

        answer = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete all game history?"
        )

        if answer:

            cursor.execute("DELETE FROM game_results")
            connection.commit()

            history_window.destroy()

            messagebox.showinfo(
                "Success",
                "Game history cleared successfully!"
            )

    # Clear History Button
    clear_button = tk.Button(
        history_window,
        text="CLEAR HISTORY",
        font=("Arial", 11, "bold"),
        bg="#D94675",
        fg=white,
        relief="flat",
        padx=20,
        pady=8,
        command=clear_history
    )

    clear_button.pack(pady=15)


# Disable Buttons
def disable_buttons():

    for row in buttons:

        for button in row:

            button.config(state="disabled")


# Button Click Function
def button_click(button):

    global current_player

    if button["text"] == "" and not game_over:

        if current_player == "X":

            button.config(text="X", fg=purple)

        else:

            button.config(text="O", fg=pink)

        winner = check_winner()

        if winner:

            if winner == "X":

                winner_name = entry_x.get().strip()

            else:

                winner_name = entry_o.get().strip()

            status.config(text=winner_name + " Wins!")

            save_result(winner_name)

            disable_buttons()

        elif all(buttons[i][j]["text"] != ""
                 for i in range(3) for j in range(3)):

            status.config(text="It's a Draw!")

            save_result("Draw")

            disable_buttons()

        else:

            if current_player == "X":

                current_player = "O"

            else:

                current_player = "X"

            status.config(text="Turn: " + current_player)


# Restart Game
def restart_game():

    global current_player, game_over

    current_player = "X"
    game_over = False

    for row in buttons:

        for button in row:

            button.config(
                text="",
                state="normal"
            )

    status.config(text="Turn: X")


# Heading
heading = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 24, "bold"),
    bg=bg_color,
    fg=purple
)

heading.pack(pady=15)


# Player X Name
label_x = tk.Label(
    root,
    text="Player X Name:",
    bg=bg_color,
    fg=white,
    font=("Arial", 11, "bold")
)

label_x.pack()

entry_x = tk.Entry(
    root,
    font=("Arial", 12)
)

entry_x.pack(pady=5)


# Player O Name
label_o = tk.Label(
    root,
    text="Player O Name:",
    bg=bg_color,
    fg=white,
    font=("Arial", 11, "bold")
)

label_o.pack()

entry_o = tk.Entry(
    root,
    font=("Arial", 12)
)

entry_o.pack(pady=5)


# Status Label
status = tk.Label(
    root,
    text="Turn: X",
    font=("Arial", 16, "bold"),
    bg=bg_color,
    fg=white
)

status.pack(pady=10)


# Game Board
board = tk.Frame(
    root,
    bg=bg_color
)

board.pack(pady=10)


# Creating 3x3 Buttons
for i in range(3):

    button_row = []

    for j in range(3):

        button = tk.Button(
            board,
            text="",
            font=("Arial", 25, "bold"),
            width=5,
            height=2,
            bg=button_color,
            fg=white,
            activebackground="#594B80",
            relief="flat",
            bd=0
        )

        button.config(
            command=lambda b=button: button_click(b)
        )

        button.grid(
            row=i,
            column=j,
            padx=5,
            pady=5
        )

        button_row.append(button)

    buttons.append(button_row)


# New Game Button
restart_button = tk.Button(
    root,
    text="NEW GAME",
    font=("Arial", 12, "bold"),
    bg="#8B5CF6",
    fg=white,
    relief="flat",
    padx=25,
    pady=8,
    command=restart_game
)

restart_button.pack(pady=8)


# Game History Button
history_button = tk.Button(
    root,
    text="GAME HISTORY",
    font=("Arial", 12, "bold"),
    bg="#594B80",
    fg=white,
    relief="flat",
    padx=25,
    pady=8,
    command=show_history
)

history_button.pack(pady=8)


# Close Database Properly
def close_game():

    connection.close()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_game)


# Run Game
root.mainloop()
