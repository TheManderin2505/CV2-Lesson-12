from tkinter import *
from tkinter.filedialog import * 
import cv2
import os


root = Tk()
root.geometry("1000x500")

def img_selection():
    
    img = askopenfile(title = 'Please Select an Image to Edit')
    if img is not None:
        print("file Sucsesfully Aquired")

    cv2.imread(img)
    cv2.imshow("Display Output",img)

#~~~~

img_slekt = Button(root,text = "Please Select\n an Image", bg = "green",bd = 0, command=img_selection)
img_slekt.place(x=10,y=10)



root.mainloop()