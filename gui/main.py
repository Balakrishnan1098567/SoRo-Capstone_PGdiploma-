import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import local_code

# Initialize the main application window
root = tk.Tk()
root.title("SoRo")
root.configure(background="Green")
root.minsize(200,200)
root.maxsize(900,672)
root.geometry("300x300+50+50")  # Set the window size

# Load and display an image
img_path = "D:\new GUI\gui\soro.jpg"  # Replace with your image path
image = Image.open(img_path)
image = image.resize((400, 400))  # Resize to fit the window
photo = ImageTk.PhotoImage(image)

image_label = tk.Label(root, image=photo)
image_label.pack()  # Pack the image at the top with padding

# Function to handle button clicks
def vehicle(button_text):
 print(f" vehicle moving {button_text}")

def claw(button_text):
 print(f" claw  {button_text}")

def camera():
 print(f" camera capturing image")

def speed(button_text):
 print(f"{button_text} speed")

# Create buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)  # Frame to hold the buttons with padding

button00 = ttk.Button(button_frame, text="VEHICLE")
button00.grid(row=0, column=0, padx=5)  # Add padding between buttons

button01 = ttk.Button(button_frame, text="Forward", command=local_code.frwrd)
button01.grid(row=0, column=1, padx=5)  # Add padding between buttons

button02 = ttk.Button(button_frame, text="Backward", command=lambda: vehicle("backward"))
button02.grid(row=0, column=2, padx=5)

button03= ttk.Button(button_frame, text="Left", command=lambda: vehicle("Left"))
button03.grid(row=0, column=3, padx=5)

button04= ttk.Button(button_frame, text="Right", command=lambda: vehicle("Right"))
button04.grid(row=0, column=4, padx=5)

button10 = ttk.Button(button_frame, text="CLAW")
button10.grid(row=1, column=0, padx=5)  # Add padding between buttons

button11 = ttk.Button(button_frame, text="open", command=lambda: claw("opened"))
button11.grid(row=1, column=1, padx=5)  # Add padding between buttons

button12 = ttk.Button(button_frame, text="close", command=lambda: claw("closed"))
button12.grid(row=1, column=2, padx=5)

button13 = ttk.Button(button_frame, text="autopilot")
button13.grid(row=1, column=3, padx=5)

button23 = ttk.Button(button_frame, text="camera_feed_button", command=lambda: camera())
button23.grid(row=2, column=2, padx=5)

button30 = ttk.Button(button_frame, text="SPEED")
button30.grid(row=3, column=0, padx=5)

button31 = ttk.Button(button_frame, text="Low", command=lambda: speed("low"))
button31.grid(row=3, column=1, padx=5)

button32 = ttk.Button(button_frame, text="Normal", command=lambda: speed("normal"))
button32.grid(row=3, column=2, padx=5)

button33 = ttk.Button(button_frame, text="High", command=lambda: speed("high"))
button33.grid(row=3, column=3, padx=5)

# Run the main application loop
root.mainloop()
