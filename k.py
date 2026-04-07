from tkinter import*
from tkinter import messagebox
from PIL import image, ImageTk

root = Tk()
root.title('denominations calculator')
root.geometry('650x400')
upload = Image.open('app_img.jpg')

upload = upload.resize(300,300)
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg='teal')
label.place(x=180, y=20)

lab1 = Label(root, text='Welcome to Denomination Counter application!', bg='teal')
lab1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    msbo = messagebox.showinfo("alert!", "wanna calculate denomination count?")
    if msbo == 'ok':
        topwin()

but1 = Button(root, text='lets start', command=msg, bg='brown', fg='white')
but1.place(x=260, y=360)

def topwin():
   top = Toplevel(root)
   top.title('currency denomination center')
   top.configure(bg='grey')
   top.geometry('600x400')

   label.place(x=230, y=50)
   entry.place(x=200, y=80)
   btn.place(x=240, y=120)
   lbl.place(x=140, y=170)

   l1.place(x=180, y=200)
   l2.place(x=180, y=230)
   l3.place(x=180, y=260)

   t1.place(x=270, y=200)
   t2.place(x=270, y=230)
   t3.place(x=270, y=260)

   top.mainloop()
root.mainloop()   