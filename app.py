import base64
import tkinter as tk
from tkinter import messagebox


PASSWORD = "opensesame"

IMAGE_DATA = (
    "iVBORw0KGgoAAAANSUhEUgAAAEAAAAAQCAYAAABAfUpbAAAACXBIWXMAAAsSAAALEgHS"
    "3X78AAAAQ0lEQVR4nO3QMQ0AAAwCIO1f2m6E4kEw4Kc6ZmbmGmGmGmGmGmGmGmGmGmGmG"
    "mGmGmGmGmGmGmGmGmGmGmGk8AAl5A2y55i8AAAAASUVORK5CYII="
)


def build_button_screen(root: tk.Tk) -> None:
    for widget in root.winfo_children():
        widget.destroy()

    root.title("Control Panel")

    container = tk.Frame(root)
    container.pack(expand=True, fill="both", padx=20, pady=20)

    for row in range(2):
        container.rowconfigure(row, weight=1, uniform="rows")
    for col in range(2):
        container.columnconfigure(col, weight=1, uniform="cols")

    buttons = [
        "Button 1",
        "Button 2",
        "Button 3",
        "Button 4",
    ]

    for index, label in enumerate(buttons):
        button = tk.Button(container, text=label, width=12, height=2)
        button.grid(row=index // 2, column=index % 2, padx=10, pady=10, sticky="nsew")


def handle_password(root: tk.Tk, password_var: tk.StringVar) -> None:
    if password_var.get() == PASSWORD:
        build_button_screen(root)
    else:
        messagebox.showerror("Incorrect password", "The password you entered is incorrect.")
        password_var.set("")


def main() -> None:
    root = tk.Tk()
    root.title("Login")
    root.geometry("420x260")

    image_bytes = base64.b64decode(IMAGE_DATA)
    photo = tk.PhotoImage(data=image_bytes)

    image_label = tk.Label(root, image=photo)
    image_label.image = photo
    image_label.pack(pady=(20, 10))

    prompt_label = tk.Label(root, text="Enter password to continue")
    prompt_label.pack()

    password_var = tk.StringVar()
    password_entry = tk.Entry(root, textvariable=password_var, show="*")
    password_entry.pack(pady=8)
    password_entry.focus_set()

    submit_button = tk.Button(
        root,
        text="Unlock",
        command=lambda: handle_password(root, password_var),
    )
    submit_button.pack(pady=8)

    root.bind(
        "<Return>",
        lambda event: handle_password(root, password_var),
    )

    root.mainloop()


if __name__ == "__main__":
    main()
