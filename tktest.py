import tkinter as tk

import pyperclip
import qrcode
from PIL import Image, ImageTk


def create_qr():
    text = pyperclip.paste()
    text_label.config(text=text)

    img = qrcode.make(text)
    scale = 1

    w, h = img.size
    img = img.resize(
        (int(w * scale), int(h * scale)),
        Image.Resampling.NEAREST
    )
    photo = ImageTk.PhotoImage(img)

    qr_label.config(image=photo)
    qr_label.image = photo  # 参照保持

root = tk.Tk()

button = tk.Button(root, text="生成", command=create_qr)
button.grid(row=0, column=0)

text_label = tk.Label(root)
text_label.grid(row=1, column=0)

qr_label = tk.Label(root)
qr_label.grid(row=1, column=1)

root.mainloop()
