import tkinter as tk

#tkinter._test()


''' Creates application window and stores it in a variable named root. Normal naming convention for the main window for referencing later when changing 
the properties of the window '''
root = tk.Tk()
# Sets title in top bar for root window
root.title("Welcome to ytDownloader!")
# Sets the size of the GUI window
root.geometry("1920x1080")


# Adds a label to the root window
label = tk.Label(root, text = "Click here to download youtube song: ")
label.grid()


txt = tk.Entry(width = 20)
txt.grid(column = 1, row = 0)


def clicked():
    label.configure(text = "I just got clicked, now downloading")
    res = "You wrote" + txt.get()
    label.configure(text = res)



btn = tk.Button(root, text = "Click here")

btn.grid(column = 2, row = 0)






# Executes Tkinter
root.mainloop()
