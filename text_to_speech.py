from tkinter import *
from gtts import gTTS
import os

window = Tk()

window.geometry("900x650")
window.title("Text To Speech")
window.config(background="lightyellow")

def text_to_speech_convertor():
    language = "ro"
    my_object = gTTS(text= enter_box.get(),lang=language,slow=False)
    my_object.save("texttospeech.wav")
    os.system("texttospeech.wav")

title = Label(window,text="Text To Speech Convertor",bg="lightyellow",font=("arial", 25))
title.place(x=350,y=50)

enter_text =  Label(window,text="Enter Text:",bg="lightyellow",font=("arial", 20))
enter_text.place(x=350,y=150)

enter_box = Entry(window,font=("arial", 15), width=50)
enter_box.place(x=350,y=200)

submit_button = Button(window,text="Submit",bg="lightyellow",font=("arial", 15),command=text_to_speech_convertor)
submit_button.place(x=350,y=250)


window.mainloop()