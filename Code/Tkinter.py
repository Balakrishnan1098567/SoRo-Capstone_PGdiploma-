from tkinter import *

root =Tk()

def myClick():
    mylabel_F = Label(root,text = "moving forward")
#     mylabel_B = Label(root,text ="moving backward")
    mylabel_F.pack()
#     mylabel_B.pack()
def myClicker():
#     mylabel_F = Label(root,text = "moving forward")
     mylabel_B = Label(root,text ="moving backward")
#     mylabel_F.pack()
     mylabel_B.pack()
def myClicker1():
#     mylabel_F = Label(root,text = "moving forward")
     mylabel_R = Label(root,text ="moving Right")
#     mylabel_F.pack()
     mylabel_R.pack()
def myClicker2():
#     mylabel_F = Label(root,text = "moving forward")
     mylabel_L = Label(root,text ="moving Left")
#     mylabel_F.pack()
     mylabel_L.pack()     
myButton = Button(root, text = "front", command = myClick)
myButton.pack()
myButtonB = Button(root, text = "BACK", command = myClicker)
myButtonB.pack()
myButtonR = Button(root, text = "RIGHT", command = myClicker1)
myButtonR.pack()
myButtonL = Button(root, text = "LEFT", command = myClicker2)
myButtonL.pack()
# myLabel1 = Label(root, text="hello")
# myLabel2 = Label(root, text="awesomeness")
# 
# # myLabel.pack()
# myLabel1.grid(row = 0, column = 0)
# myLabel2.grid(row = 1, column = 0)
root.mainloop()