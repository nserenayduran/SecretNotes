from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_and_encrypt():
    title=title_entry.get()
    message=text_text.get(1.0,END)
    master=master_key_entry.get()

    if len(title)==0 or len(message)==0 or len(master)==0:
        messagebox.showerror("Error","Please enter all info")
    else:
        message_encrypted = encode(master, message)
        try:
            with open("mysecret.txt", "a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:
            with open("mysecret.txt", "w") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        finally:
            title_entry.delete(0, END)
            text_text.delete(1.0, END)
            master_key_entry.delete(0, END)
def decrypt_notes():
    message_encrypted = text_text.get(1.0, END)
    master_secret=master_key_entry.get()
    if len(message_encrypted)==0 or len(master_secret)==0:
        messagebox.showerror("Error","Please enter all info")
    else:
        try:
            decrypted_message = decode(master_secret, message_encrypted)
            text_text.delete(1.0, END)
            text_text.insert(1.0, decrypted_message)
            master_key_entry.delete(0, END)
        except:
            messagebox.showerror("Error","Please enter encrypted text")
window=Tk()
window.title("Secret Notes")
window.minsize(400,400)

def add_image():
    global photo
    img = Image.open("secret.jpg")
    img = img.resize((100, 100))
    photo = ImageTk.PhotoImage(img)
    image_label = Label(window, image=photo)
    image_label.pack(pady=10)
add_image()


title_label=Label(text="Enter your title",bg="white",fg="black")
title_label.pack(pady=10)

title_entry=Entry(width=40,bg="white",fg="black")
title_entry.pack(pady=10)

text_label=Label(text="Enter your secret",bg="white",fg="black")
text_label.pack(pady=10)

text_text=Text(width=50,height=25,bg="white",fg="black")
text_text.pack(pady=10)

master_key_label=Label(text="Enter your master key",bg="white",fg="black")
master_key_label.pack(pady=10)

master_key_entry=Entry(width=40,bg="white",fg="black")
master_key_entry.pack(pady=10)


save_encrypt_button = Button(text="Save&Encrypt", bg="white", fg="black",command=save_and_encrypt)
save_encrypt_button.pack(pady=10)


decrypt_button=Button(text="Decrypt", bg="white", fg="black",command=decrypt_notes)
decrypt_button.pack(pady=10)



window.mainloop()

