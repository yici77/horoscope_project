import tkinter as tk
from tkinter import Scrollbar
from PIL import Image, ImageTk
import os

tk_images = []


def load(folder_name):
    folder_path = folder_name

    canvas.delete("all")

    image_files = [f for f in os.listdir(
        folder_path) if f.endswith(('jpg', 'jpeg', 'png'))]

    image_width = 600
    left_margin = 0

    canvas_width = canvas.winfo_width()
    if canvas_width < 1000:
        cols = 1
        image_width = int(canvas_width * 0.9)
        left_margin = int(canvas_width * 0.1) // 2
    elif canvas_width < 1820:
        cols = 1
        image_width = 900
        left_margin = (canvas_width - image_width) // 2
    else:
        cols = 2
        image_width = 900
        left_margin = int(canvas_width - 2 * image_width) * 2 // 5

    image_height = image_width * 2 // 3

    for i, image_file in enumerate(image_files):
        img = Image.open(os.path.join(folder_path, image_file))
        img = img.resize((image_width, image_height))
        tk_img = ImageTk.PhotoImage(img)

        tk_images.append(tk_img)

        row = i // cols
        col = i % cols
        x_pos = col * (image_width + left_margin // 2) + left_margin
        y_pos = row * (image_height + 50)

        canvas.create_image(x_pos, y_pos,
                            image=tk_img, anchor="nw")

    canvas.config(scrollregion=canvas.bbox("all"))

path = os.path.abspath('.')

root = tk.Tk()
root.title("星座運勢分析")

frame_buttons = tk.Frame(root, padx=10, pady=15)
frame_buttons.pack(side="top", fill="x")

button1 = tk.Button(frame_buttons, text="每日運勢", font=("SimSun", 12),
                    relief="groove", width=20, height=2, command=lambda: load("day"))
button1.pack(side="left", padx=10)
button1.bind("<Enter>", lambda e: button1.config(bg="#F5F5DC"))
button1.bind("<Leave>", lambda e: button1.config(bg="SystemButtonFace"))

button2 = tk.Button(frame_buttons, text="每週運勢", font=("SimSun", 12),
                    relief="groove", width=20, height=2, command=lambda: load("week"))
button2.pack(side="left", padx=10)
button2.bind("<Enter>", lambda e: button2.config(bg="#F5F5DC"))
button2.bind("<Leave>", lambda e: button2.config(bg="SystemButtonFace"))

button3 = tk.Button(frame_buttons, text="每月運勢", font=("SimSun", 12),
                    relief="groove", width=20, height=2, command=lambda: load("month"))
button3.pack(side="left", padx=10)
button3.bind("<Enter>", lambda e: button3.config(bg="#F5F5DC"))
button3.bind("<Leave>", lambda e: button3.config(bg="SystemButtonFace"))

frame_canvas = tk.Frame(root)
frame_canvas.pack(side="bottom", fill="both", expand=True)

canvas = tk.Canvas(frame_canvas, bg="#F5F5DC", width=900, height=600)
canvas.pack(side="left", fill="both", expand=True)
canvas.bind_all("<MouseWheel>", lambda event: canvas.yview_scroll(
    int(-1*(event.delta/120)), "units"))

vsb = Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
vsb.pack(side="right", fill="y")

canvas.config(yscrollcommand=vsb.set)

root.mainloop()

#pip install pyinstaller
#終端機輸入以下code
#pyinstaller --onefile --noconsole --distpath D:/Star_project/dist D:/Star_project/gui.py
#exe檔要從dist資料夾移出來跟主程式同一個路徑才可以讀到圖檔