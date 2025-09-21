# token_generator_gui_preview.py
import datetime
import os
from PIL import Image, ImageDraw, ImageFont, ImageTk # type: ignore
import tkinter as tk
from tkinter import messagebox

# Color for each token type
TOKEN_COLORS = {
    "A": "red",
    "B": "blue",
    "C": "green"
}

def generate_token_image(token_type):
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M:%S")
    today_str = now.strftime("%Y-%m-%d")

    # Check last date
    if os.path.exists("token_date.txt"):
        with open("token_date.txt", "r") as f:
            last_date = f.read().strip()
    else:
        last_date = ""

    # Counter file for each token type
    counter_file = f"token_counter_{token_type}.txt"

    # Reset counter if date changed
    if last_date != today_str:
        last_number = 0
    else:
        try:
            with open(counter_file, "r") as file:
                content = file.read().strip()
                last_number = int(content) if content else 0
        except FileNotFoundError:
            last_number = 0

    new_number = last_number + 1

    # Save new number and date
    with open(counter_file, "w") as file:
        file.write(str(new_number))
    with open("token_date.txt", "w") as file:
        file.write(today_str)

    token_text = f"{token_type}-{new_number}"
    full_text = f"{token_type} Token\n{date_str}\nNo: {new_number}"

    # ---- Create token image ----
    width, height = 600, 300
    img = Image.new("RGB", (width, height), color="white")
    draw = ImageDraw.Draw(img)

    # Add logo centered at top
    logo_path = "logo.png"
    if os.path.exists(logo_path):
        logo = Image.open(logo_path)
        logo.thumbnail((120, 120))
        logo_x = (width - logo.width) // 2
        img.paste(logo, (logo_x, 20))

    # Add token type text big & bold
    try:
        font_big = ImageFont.truetype("arialbd.ttf", 60)
        font_small = ImageFont.truetype("arial.ttf", 30)
    except:
        font_big = ImageFont.load_default()
        font_small = ImageFont.load_default()

    token_color = TOKEN_COLORS.get(token_type, "black")
    token_text_width, _ = draw.textsize(token_text, font=font_big)
    draw.text(((width - token_text_width) / 2, 160), token_text, fill=token_color, font=font_big)
    draw.text((50, 230), f"Date & Time: {date_str}", fill="black", font=font_small)

    img_file = f"token_{token_type}_{new_number}.png"
    img.save(img_file)

    return full_text, img_file, img

# ---- GUI ----
def create_token(token_type):
    text, img_file, img = generate_token_image(token_type)
    messagebox.showinfo("Token Generated", f"{text}\nImage saved as: {img_file}")

    # Update live preview
    img_preview = img.resize((400, 200))
    img_preview_tk = ImageTk.PhotoImage(img_preview)
    preview_label.config(image=img_preview_tk) # type: ignore
    preview_label.image = img_preview_tk  # type: ignore # Keep reference

root = tk.Tk()
root.title("Token Generator with Live Preview")
root.geometry("500x500")

tk.Label(root, text="Click a button to generate a token:", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

btn_a = tk.Button(frame, text="Token A", width=10, height=2, bg="red", fg="white", command=lambda: create_token("A"))
btn_a.pack(side="left", padx=10)

btn_b = tk.Button(frame, text="Token B", width=10, height=2, bg="blue", fg="white", command=lambda: create_token("B"))