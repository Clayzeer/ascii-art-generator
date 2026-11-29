from scii_gnt import sc_gnt
import tkinter as tk

win = tk.Tk()
win.title('Генратор SCII - изображений')
win.geometry('300x300')
pole = tk.Text(
    win,
    font = ('Consolas', 8),
    bg = 'black',
    fg = 'white',
    wrap = 'none'
)

pole.pack(fill = 'both', expand = True)
pole.insert('1.0', sc_gnt())
win.mainloop()