import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import pygame
import os

# Initialize pygame mixer
pygame.mixer.init()

recipient_name = "Akhtar Zia"  # Change the name here

# Setup App
app = tk.Tk()
app.title("Gift for You")
app.geometry("700x700")
app.minsize(600, 600)
app.configure(bg="#FDEFF2")

# Canvas for background
canvas = tk.Canvas(app, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Background image
bg_image_path = "bg.jpg"
bg_photo = None
if os.path.exists(bg_image_path):
    bg_img = Image.open(bg_image_path).resize((500, 500))
    bg_photo = ImageTk.PhotoImage(bg_img)
    canvas.create_image(0, 0, image=bg_photo, anchor="nw")

# Fonts
font_big = ("Segoe Script", 26, "bold")
font_small = ("Comic Sans MS", 14, "bold")

# Music file
music_file = "music.mp3"
music_var = tk.BooleanVar()

def toggle_music():
    if music_var.get():
        if os.path.exists(music_file):
            pygame.mixer.music.load(music_file)
            pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.stop()

# Page management
pages = []
current_page = 0

def show_page(index):
    global current_page
    for p in pages:
        p.place_forget()
    pages[index].place(relx=0.5, rely=0.5, anchor="center")
    current_page = index
    on_page_change()

def next_page():
    if current_page < len(pages) - 1:
        show_page(current_page + 1)

def prev_page():
    if current_page > 0:
        show_page(current_page - 1)

# PAGE 1
page1 = tk.Frame(canvas, bg="#FFDEE9", bd=6, relief="ridge")
fade_label1 = tk.Label(page1, text="", font=font_big, bg="#FFDEE9", fg="#800000")
fade_label1.pack(pady=40)

ttk.Checkbutton(page1, text="🔊 Play Music", variable=music_var, command=toggle_music).pack(pady=10)

frame1_btns = tk.Frame(page1, bg="#FFDEE9")
frame1_btns.pack(pady=20)
ttk.Button(frame1_btns, text="➡️ Next", command=next_page).pack()

def animate_page1():
    full_text = "🎁 A Gift for You 🎁"
    fade_label1.config(text="")
    def fade(i=0):
        if i <= len(full_text):
            fade_label1.config(text=full_text[:i])
            app.after(50, fade, i + 1)
    fade()

# PAGE 2
page2 = tk.Frame(canvas, bg="#FFF0F5", bd=6, relief="ridge")
fade_label2 = tk.Label(page2, text="", font=font_big, bg="#FFF0F5", fg="#4B0082")
fade_label2.pack(pady=40)

frame2_btns = tk.Frame(page2, bg="#FFF0F5")
frame2_btns.pack(pady=20)
ttk.Button(frame2_btns, text="🔙 Back", command=prev_page).grid(row=0, column=0, padx=5)
ttk.Button(frame2_btns, text="➡️ Next", command=next_page).grid(row=0, column=1, padx=5)

def animate_page2():
    full_text = f"💌 Dear {recipient_name},\n\nYou are truly special! 🌸"
    fade_label2.config(text="")
    def fade(i=0):
        if i <= len(full_text):
            fade_label2.config(text=full_text[:i])
            app.after(50, fade, i + 1)
    fade()

# PAGE 3
page3 = tk.Frame(canvas, bg="#E6E6FA", bd=6, relief="ridge")
gift_label = tk.Label(page3, bg="#E6E6FA")
gift_label.pack(pady=20)
final_label = tk.Label(page3, text="", font=font_big, bg="#E6E6FA", fg="#8B008B")
final_label.pack()

frame3_btns = tk.Frame(page3, bg="#E6E6FA")
frame3_btns.pack(pady=20)
ttk.Button(frame3_btns, text="🔙 Back", command=prev_page).grid(row=0, column=0, padx=5)
ttk.Button(frame3_btns, text="➡️ Next", command=next_page).grid(row=0, column=1, padx=5)

gift_image_path = "asa.png"

def animate_page3():
    gift_label.config(text="🎁", font=("Arial", 48))
    final_label.config(text="")
    def reveal(step=0):
        if step == 0:
            app.after(400, reveal, 1)
        elif step == 1:
            if os.path.exists(gift_image_path):
                img = Image.open(gift_image_path).resize((500, 500))
                photo = ImageTk.PhotoImage(img)
                gift_label.config(image=photo)
                gift_label.image = photo
                gift_label.config(text="")
            else:
                gift_label.config(text="[❌ Gift Image Missing]", font=font_small, fg="red")
            app.after(400, reveal, 2)
        elif step == 2:
            full_text = "With Love 💖"
            def fade(i=0):
                if i <= len(full_text):
                    final_label.config(text=full_text[:i])
                    app.after(80, fade, i + 1)
            fade()
    reveal()

# PAGE 4 (Single Pic)
page4 = tk.Frame(canvas, bg="#FAF0E6", bd=6, relief="ridge")
pic_label = tk.Label(page4, bg="#FAF0E6")
pic_label.pack(pady=30)
caption_label = tk.Label(page4, text="🌅 A Beautiful Memory 🌸", font=font_big, bg="#FAF0E6", fg="#2E8B57")
caption_label.pack()

frame4_btns = tk.Frame(page4, bg="#FAF0E6")
frame4_btns.pack(pady=20)
ttk.Button(frame4_btns, text="🔙 Back", command=prev_page).grid(row=0, column=0, padx=5)
ttk.Button(frame4_btns, text="➡️ Next", command=next_page).grid(row=0, column=1, padx=5)

page4_image_path = "page4_image.jpg"

def animate_page4():
    if os.path.exists(page4_image_path):
        img = Image.open(page4_image_path).resize((500, 500))
        photo = ImageTk.PhotoImage(img)
        pic_label.config(image=photo)
        pic_label.image = photo
    else:
        pic_label.config(text="[❌ Image Missing]", font=font_small, fg="red")

# PAGE 5 (Gallery)
page5 = tk.Frame(canvas, bg="#F0FFF0", bd=6, relief="ridge")
gallery_label = tk.Label(page5, text="📸 Memory Gallery", font=font_big, bg="#F0FFF0", fg="#006400")
gallery_label.pack(pady=10)

gallery_frame = tk.Frame(page5, bg="#F0FFF0")
gallery_frame.pack()

gallery_images = ["gallery1.jpg",
                  "gallery2.jpg",
                  "gallery3.jpg",
                  "gallery4.jpg", 
                  "gallery5.jpg",
                  "gallery6.jpg"
                  ]
gallery_thumbnails = []

def animate_page5():
    gallery_frame.pack_forget()
    gallery_frame.pack()
    for widget in gallery_frame.winfo_children():
        widget.destroy()
    row = col = 0
    for path in gallery_images:
        if os.path.exists(path):
            img = Image.open(path).resize((160, 120))
            photo = ImageTk.PhotoImage(img)
            gallery_thumbnails.append(photo)
            lbl = tk.Label(gallery_frame, image=photo, bg="#F0FFF0")
        else:
            lbl = tk.Label(gallery_frame, text="❌ Missing", font=font_small, fg="red", bg="#F0FFF0", width=20, height=7)
        lbl.grid(row=row, column=col, padx=10, pady=10)
        col += 1
        if col == 3:
            row += 1
            col = 0

frame5_btns = tk.Frame(page5, bg="#F0FFF0")
frame5_btns.pack(pady=10)
ttk.Button(frame5_btns, text="🔙 Back", command=prev_page).grid(row=0, column=0, padx=5)
ttk.Button(frame5_btns, text="🏁 Finish", command=app.quit).grid(row=0, column=1, padx=5)

# Setup Pages
pages = [page1, page2, page3, page4, page5]

def on_page_change():
    if current_page == 0:
        animate_page1()
    elif current_page == 1:
        animate_page2()
    elif current_page == 2:
        animate_page3()
    elif current_page == 3:
        animate_page4()
    elif current_page == 4:
        animate_page5()

# Start
show_page(0)
app.mainloop()
