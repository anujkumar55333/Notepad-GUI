from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os 

# Global variables - font family, font size and font Style track kerne ke liye
current_font_family = "Arial"
current_font_size = 15
current_font_style = ""
file = None

# newfile function - for create new file 
def newfile():
    global file
    root.title("Untitled - Notepad")
    file = None
    TextArea.delete(1.0, END)

# openfile function - for open a saved file
def openfile():
    global file
    file = askopenfilename(defaultextension=".txt", filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file == "":
        file = None
    else:
        root.title(os.path.basename(file) + " - Notepad")
        TextArea.delete(1.0, END)
        f = open(file, "r")
        TextArea.insert(1.0, f.read())
        f.close()

# savefile function - for save current file
def savefile():
    global file
    if file == None:
        file = asksaveasfilename(initialfile="Untitled.txt", defaultextension=".txt", filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file == "":
            file = None
        else:
            f = open(file, "w")
            f.write(TextArea.get(1.0, END))
            f.close()
            root.title(os.path.basename(file) + " - Notepad")
    else:
        f = open(file, "w")
        f.write(TextArea.get(1.0, END))
        f.close()

# quitapp function - for exit 
def quitapp():
    root.destroy()

def cut():
    TextArea.event_generate("<<Cut>>")
def copy():
    TextArea.event_generate("<<Copy>>")
def paste():
    TextArea.event_generate("<<Paste>>")
def about():
    showinfo("Notepad", "Notepad is created by Anuj Kumar")

# changefamily function - for change fontfamily and save current fontsize, fontstyle
def changefamily(new_family):
    global current_font_family
    current_font_family = new_family
    TextArea.config(font=(current_font_family, current_font_size, current_font_style))

# changesize function - for change font size and save current fontfamily, fontstyle
def changesize(new_size):
    global current_font_size
    current_font_size = new_size
    TextArea.config(font=(current_font_family, current_font_size, current_font_style))

# changestyle function - for change font style and save current fontfamily, fontsize
def changestyle(new_style):
    global current_font_style
    current_font_style = new_style
    TextArea.config(font=(current_font_family, current_font_size, current_font_style))


if __name__ == "__main__":
    root = Tk()
    root.title("Notepad")
    root.geometry("600x700")

# TextArea and Scrollbar
    TextArea = Text(root, font=(current_font_family, current_font_size, current_font_style))
    scroll = Scrollbar(root)
    scroll.pack(side=RIGHT, fill=Y)
    scroll.config(command=TextArea.yview)
    TextArea.pack(expand=True, fill=BOTH)
    TextArea.config(yscrollcommand=scroll.set)

# menubar   
    menubar = Menu(root)
# file menu 
    filemenu = Menu(menubar, tearoff=0)
    filemenu.add_command(label="New", command=newfile)
    filemenu.add_command(label="Open", command=openfile)
    filemenu.add_command(label="Save", command=savefile)
    filemenu.add_separator()
    filemenu.add_command(label="Exit", command=quitapp)
    menubar.add_cascade(label="File", menu=filemenu)

# edit menu
    editmenu = Menu(menubar, tearoff=0)
    editmenu.add_command(label="Cut", command=cut)
    editmenu.add_command(label="Copy", command=copy)
    editmenu.add_command(label="Paste", command=paste)
    menubar.add_cascade(label="Edit", menu=editmenu)

# help menu
    helpmenu = Menu(menubar, tearoff=0)
    helpmenu.add_command(label="About Notepad", command=about)
    menubar.add_cascade(label="Help", menu=helpmenu)

# font family menu
    fontmenu = Menu(menubar, tearoff=0)
    fontmenu.add_command(label="Arial", command=lambda:changefamily("Arial"))
    fontmenu.add_command(label="Dubai", command=lambda:changefamily("Dubai"))
    fontmenu.add_command(label="Consolas", command=lambda:changefamily("Consolas"))
    fontmenu.add_command(label="Algerian", command=lambda:changefamily("Algerian"))
    fontmenu.add_command(label="Bahnschrift", command=lambda:changefamily("Bahnschrift"))
    fontmenu.add_command(label="Gigi", command=lambda:changefamily("Gigi"))
    fontmenu.add_command(label="Mangal", command=lambda:changefamily("Mangal"))
    fontmenu.add_command(label="Gill Sans MT", command=lambda:changefamily("Gill Sans MT"))
    fontmenu.add_command(label="Ink Free", command=lambda:changefamily("Ink Free"))
    fontmenu.add_command(label="Wide Latin", command=lambda:changefamily("Wide Latin"))
    menubar.add_cascade(label="Font Family", menu=fontmenu)

# font size menu
    sizemenu = Menu(menubar, tearoff=0)
    sizemenu.add_command(label="8", command=lambda: changesize(8))
    sizemenu.add_command(label="9", command=lambda: changesize(9))
    sizemenu.add_command(label="10", command=lambda: changesize(10))
    sizemenu.add_command(label="11", command=lambda: changesize(11))
    sizemenu.add_command(label="12", command=lambda: changesize(12))
    sizemenu.add_command(label="14", command=lambda: changesize(14))
    sizemenu.add_command(label="16", command=lambda: changesize(16))
    sizemenu.add_command(label="18", command=lambda: changesize(18))
    sizemenu.add_command(label="20", command=lambda: changesize(20))
    sizemenu.add_command(label="22", command=lambda: changesize(22))
    sizemenu.add_command(label="24", command=lambda: changesize(24))
    sizemenu.add_command(label="26", command=lambda: changesize(26))
    sizemenu.add_command(label="28", command=lambda: changesize(28))
    sizemenu.add_command(label="36", command=lambda: changesize(36))
    sizemenu.add_command(label="48", command=lambda: changesize(48))
    sizemenu.add_command(label="72", command=lambda: changesize(72))
    menubar.add_cascade(label="Font Size", menu=sizemenu)

# font style menu
    stylemenu=Menu(menubar, tearoff=0)
    stylemenu.add_command(label="Normal", command=lambda:changestyle(""))
    stylemenu.add_command(label="Bold", command=lambda:changestyle("bold"))
    stylemenu.add_command(label="Italic", command=lambda:changestyle("italic"))
    stylemenu.add_command(label="Bold Italic", command=lambda:changestyle("bold italic"))
    menubar.add_cascade(label="Font Style", menu=stylemenu)
  
    root.config(menu=menubar)

    root.mainloop()