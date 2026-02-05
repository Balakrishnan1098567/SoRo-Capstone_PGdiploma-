import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import local_code

# Initialize the main application window
root = tk.Tk()
root.title("SoRo")
root.configure(background="Green")
root.minsize(200, 200)
root.maxsize(900, 672)
root.geometry("300x300+50+50")  # Set the window size

# Load and display an image
img_path = "soro.png"  # Replace with your image path
image = Image.open(img_path)
image = image.resize((400, 400))  # Resize to fit the window
photo = ImageTk.PhotoImage(image)

image_label = tk.Label(root, image=photo)
image_label.pack()  # Pack the image at the top with padding

# Function to handle button clicks
def vehicle(button_text):
    print(f" vehicle moving {button_text}")

def claw(button_text):
    print(f" claw {button_text}")

def camera():
    print(f" camera capturing image")


# Continuous command functions
def continuous_command(command_func, *args):
    command_func(*args)
    global command_id
    command_id = root.after(50, continuous_command, command_func, *args)

def stop_command():
    if command_id:
        root.after_cancel(command_id)

# Create buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)  # Frame to hold the buttons with padding

button00 = ttk.Button(button_frame, text="VEHICLE")
button00.grid(row=0, column=0, padx=5)  # Add padding between buttons

button01 = ttk.Button(button_frame, text="Forward")
button01.grid(row=0, column=1, padx=5)
button01.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.frwrd))
button01.bind('<ButtonRelease-1>', lambda event: stop_command())

button02 = ttk.Button(button_frame, text="Backward")
button02.grid(row=0, column=2, padx=5)
button02.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.bkwrd))
button02.bind('<ButtonRelease-1>', lambda event: stop_command())

button03 = ttk.Button(button_frame, text="Left")
button03.grid(row=0, column=3, padx=5)
button03.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.lft))
button03.bind('<ButtonRelease-1>', lambda event: stop_command())

button04 = ttk.Button(button_frame, text="Right")
button04.grid(row=0, column=4, padx=5)
button04.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.ryt))
button04.bind('<ButtonRelease-1>', lambda event: stop_command())

button10 = ttk.Button(button_frame, text="CLAW")
button10.grid(row=1, column=0, padx=5)  # Add padding between buttons

button11 = ttk.Button(button_frame, text="open")
button11.grid(row=1, column=1, padx=5)
button11.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.clawOpen))
button11.bind('<ButtonRelease-1>', lambda event: stop_command())

button12 = ttk.Button(button_frame, text="close")
button12.grid(row=1, column=2, padx=5)
button12.bind('<ButtonPress-1>', lambda event: continuous_command(local_code.clawClose))
button12.bind('<ButtonRelease-1>', lambda event: stop_command())


button23 = ttk.Button(button_frame, text="camera_feed_button", command=lambda: camera())
button23.grid(row=2, column=2, padx=5)



# Initialize command_id
command_id = None

# Run the main application loop
root.mainloop()
