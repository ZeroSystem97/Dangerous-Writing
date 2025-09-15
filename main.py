import tkinter
from tkinter import *
from tkinter import filedialog, messagebox

INACTIVITY_TIMEOUT_MS = 10000
inactivity_after_id = None

def new_file():
    text_area.delete(1.0, END)

def open_file():
    file_path = filedialog.askopenfilename(defaultextension=".txt",
                                           filetypes=[("Text Documents","*.txt"), ("All Files","*.*")])
    if file_path:
        text_area.delete(1.0, END)
        with open(file_path, "r") as file:
            text_area.insert(END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Documents","*.txt"), ("All Files","*.*")])
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get(1.0, END))

def exit_editor():
    if messagebox.askokcancel("Quit", "Do you want to exit?"):
        window.destroy()


def reset_inactivity_timer(event=None):
    global inactivity_after_id
    if inactivity_after_id is not None:
        window.after_cancel(inactivity_after_id)
        inactivity_after_id = None
    inactivity_after_id = window.after(INACTIVITY_TIMEOUT_MS, new_file)

window = Tk()
window.title("Dangerous Writing")
window.geometry("800x600")

# text area
text_area = Text(
    window,
    wrap=WORD,
    undo=True,
    bg="white",
    fg="black",
    insertbackground="black",   # caret color
    insertwidth=3,               # caret thickness (pixels)
    insertofftime=200,           # blink off ms
    insertontime=600             # blink on ms
)
scrollbar = Scrollbar(window, command=text_area.yview, bg="grey")
text_area.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side=RIGHT, fill=Y)
text_area.pack(fill=BOTH, expand=True)

# ensure caret is visible immediately
text_area.focus_set()

# bind events for inactivity timer
text_area.bind("<Key>", reset_inactivity_timer)
text_area.bind("<<Paste>>", reset_inactivity_timer)
text_area.bind("<<Cut>>", reset_inactivity_timer)

reset_inactivity_timer()

# menu bar
menu_bar = Menu(window)

file_menu = Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)
menu_bar.add_cascade(label="File", menu=file_menu)

window.config(menu=menu_bar)

window.mainloop()