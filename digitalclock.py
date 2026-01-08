import requests
from tkinter import *
from datetime import datetime, date
from time import strftime

#customising the window
window=Tk()
window.title("digiclock")
window.geometry("360x360")
window.configure(background="#6BEDCE")
icon=PhotoImage(file="image.png")
window.iconphoto(True,icon)

#creating a label

label=Label(window,text="welcome to digilock!",
            font=("script",80)
            ,fg="black"
            ,bg="#6BEDCE")

label.place(x=610,y=900)
label_time=Label(window, text="present time",font=('ariel',25,'bold'))
label_date=Label()
#updating to the present time
def update():
    ctime = strftime("%H:%M:%S %p")
    label_time.config(text=ctime)
    label_time.after(1000, update)
    label_time.config(background="#6BEDCE",font=("ariel",100,'bold'))
    label_time.pack()
    label_time.place(x=400,y=200)

    #setting up the date
    today=date.today()
    label_date.config(text=today)
    label_date.config(background="#6BEDCE",font=("ariel",30),fg="#3d5497")
    label_date.pack()
    label_date.place(x=640,y=350)
       
#to update the time continously
update()

#setting up the alarm clock
button1=Button(window,text="click here to set alarm")
button1.pack()
button1.place(x=600,y=400)

label2=Label(window,text="present date: ",font=("underline",25),bg="#6BEDCE",fg="#ae6b4e")
label2.place(x=420,y=350)
#set alarm clock

def alarm():
    # Infinite Loop
    while True:
        # Set Alarm 
        set_alarm = f"{hour.get()}:{minute.get()}:{second.get()}"

        # Wait for one seconds
        time.sleep(1)

        # Get current time
        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        # Check whether set alarm is equal to current time or not
        if current_time == set_alarm:
            print("Time to Wake up")
            # Playing sound
           

label3=Label(window,text="DIGICLOCK!",font=("monotype corsiva",100),bg="#6BEDCE",fg="#00358a")
label3.place(x=0,y=0)

#to set up temperature









window.mainloop()