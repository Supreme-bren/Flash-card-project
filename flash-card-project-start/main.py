import csv
from tkinter import *
import pandas
import random
import sys

BACKGROUND_COLOR = "#B1DDC6"
active_pair = ()
task_id = None
#----------------------------------------------DATA----------------------------------------#
try:
    data_frame = pandas.read_csv("data/latin_affixes.csv") #Link to which dataset you want to use for the flashcards
    word_list = [(value.Affix, value.Meaning) for (key, value) in data_frame.iterrows()] #Change the name of the csv headers to match your dataset
except FileNotFoundError as error:
    print("Could not find the location of the file")
    print("Error message: ",error)
    sys.exit(-1)


#----------------------------------------------CANCEL_SCHEDULED_TASK-----------------------#

def cancel_task():
    global task_id
    if task_id:
        window.after_cancel(task_id)

#----------------------------------------------NEW CARD -----------------------------------#

def new_card():
    global card_image, active_pair,task_id
    cancel_task()
    card_image = PhotoImage(file="./images/card_front.png")
    canvas.itemconfig(card_img,image=card_image)
    canvas.itemconfig(card_title,text="Latin Affix",fill="black") #Change the title name of front flashcard side
    word_pair = random.choice(word_list)
    active_pair = word_pair
    canvas.itemconfig(card_word,text=f"{word_pair[0]}",fill="black")
    task_id = window.after(5000,flip_card,word_pair[1]) #Set the time for the flash card flip




#----------------------------------------------FLIP CARD ----------------------------------#

def flip_card(english_word):
    global card_image
    card_image = PhotoImage(file="./images/card_back.png")
    canvas.itemconfig(card_img,image=card_image)
    canvas.itemconfig(card_title,text="Meaning",fill="white") #Can change the flip side title name to match the data you choose
    canvas.itemconfig(card_word,text=english_word,fill="white")

#----------------------------------------------SAVE WORDS ------------------------------

def save():
    global active_pair
    front_side = active_pair[0]
    back_side = active_pair[1]
    word_list.remove(active_pair)
    new_row = (front_side,back_side)
    with open("./words_saved.csv","a",newline='') as file:
        writer = csv.writer(file)
        writer.writerow(new_row)


#---------------------------------------------COMBINED FUNCTION-------------------------
def combined_function():
    save()
    new_card()


#----------------------------------------------UI -----------------------------------------#

window = Tk()
window.title("Flashcard")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

#Canvas card front UI
canvas= Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_image = PhotoImage(file="./images/card_front.png")
card_img = canvas.create_image(400,263,image = card_image)
card_title = canvas.create_text(400,150,text="French",font=("Ariel",40,"italic"),fill="black") #Can change the name of one side to match your data
card_word = canvas.create_text(400,263,text="",font=("Ariel",60,"bold"),fill="black")
wrong_image = PhotoImage(file="./images/wrong.png")
right_image = PhotoImage(file="./images/right.png")

#Defining Buttons and labels
wrong = Button(image=wrong_image, highlightthickness=0,command=combined_function)
right = Button(image=right_image,highlightthickness=0,command=new_card)

#Tkinter layout
canvas.grid(row=0,column=0,columnspan=2)
wrong.grid(row=1,column=0)
right.grid(row=1,column=1)

new_card()

window.mainloop()