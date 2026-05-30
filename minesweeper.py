from tkinter import Tk, Button, Label, Frame, Entry
from PIL import Image, ImageTk
from random import randint

global mines, x, y
mines, x, y = None, None, None

getColour = ["#0000ff", "#007700", "#ff0000", "#7700ff","#800000", "#00aaaa", "#121212", "#555555"]

def main():
    global mines, x, y
    customWin = Tk()
    customWin.geometry("315x310")

    leftFrame = Frame(customWin)
    leftFrame.place(x = 5, y = 5, width = 150, height = 300)

    xLabel = Label(leftFrame, text = "Enter Horizontal Grid Size:")
    xEntry = Entry(leftFrame)

    yLabel = Label(leftFrame, text = "Enter Vertical Grid Size:")
    yEntry = Entry(leftFrame)

    minesLabel = Label(leftFrame, text = "Enter Number of Mines:")
    minesEntry = Entry(leftFrame)

    Label(leftFrame, text = " ").pack()
    xLabel.pack()
    xEntry.pack()

    Label(leftFrame, text = " ").pack()
    yLabel.pack()
    yEntry.pack()

    Label(leftFrame, text = " ").pack()
    minesLabel.pack()
    minesEntry.pack()

    Label(leftFrame, text = " ").pack()

    def setCustoms():
        global mines, x, y
        x = int(xEntry.get()) if xEntry.get() != "" else x
        y = int(yEntry.get()) if yEntry.get() != "" else y
        mines = int(minesEntry.get()) if minesEntry.get() != "" else mines
        customWin.destroy()
    
    def easy():
        global mines, x, y
        mines, x, y = 10, 9, 9
        customWin.destroy()
    
    def medium():
        global mines, x, y
        mines, x, y = 40, 16, 16
        customWin.destroy()
    
    def hard():
        global mines, x, y
        mines, x, y = 99, 30, 16
        customWin.destroy()

    Button(leftFrame, text = "Continue", command = setCustoms).pack()
    Label(leftFrame, text = " ").pack()

    rightFrame = Frame(customWin)
    rightFrame.place(x = 160, y = 5, width = 150, height = 300)

    Label(rightFrame, text = "Preset Values:").pack()
    Label(rightFrame, text = " ").pack()

    Button(rightFrame, text = "Easy", command = easy).pack()
    Label(rightFrame, text = "9 x 9 grid with 10 mines").pack()
    Label(rightFrame, text = " ").pack()

    Button(rightFrame, text = "Medium", command = medium).pack()
    Label(rightFrame, text = "16 x 16 grid with 40 mines").pack()
    Label(rightFrame, text = " ").pack()

    Button(rightFrame, text = "Expert", command = hard).pack()
    Label(rightFrame, text = "16 x 30 grid with 99 mines").pack()
    Label(rightFrame, text = " ").pack()
    
    if (mines, x, y) != (None, None, None):
        Button(rightFrame, text = "Use Previous Values", command = customWin.destroy).pack()
        Label(rightFrame, text = " ").pack()
    
    Button(leftFrame, text = "Exit", command = exit).pack()
    Label(leftFrame, text = " ").pack()

    customWin.mainloop()

    win = Tk()
    win.geometry(f"{50 * x + 10}x{50 * y + 65}")

    def reset():
        win.destroy()
        main()

    def gameOver():
        frame = Frame(bg = "#eeeeee", borderwidth = 1, relief = "solid")
        frame.place(y = 55, x = 55, width = (x-2) * 50, height = (y-2) * 50)
        Label(frame, text = "Game Over!", font = ("Arial",20)).pack(padx=25, pady=25)
        Button(frame, text = "Reset", command = reset, font = ("Arial",20), bg = "#cccccc").pack(padx=25, pady=25)
        Button(frame, text = "Quit", command = win.destroy, font = ("Arial",20), bg = "#cccccc").pack(padx=25, pady=25)

    board = [[0 for i in range(x)] for _ in range(y)]
    flagIcon = ImageTk.PhotoImage(Image.open("flag.png"))
    mineIcon = ImageTk.PhotoImage(Image.open("mine.png"))
    global firstClick
    firstClick = True

    def winCheck():
        notShown = 0
        for i in board:
            for j in i:
                if not j.shown:
                    notShown += 1
        if notShown == mines:
            frame = Frame(bg = "#eeeeee", borderwidth = 1, relief = "solid")
            frame.place(y = 55, x = 55, width = (x-2) * 50, height = (y-2) * 50)
            Label(frame, text = "You Win!", font = ("Arial",20)).pack(padx=25, pady=25)
            Button(frame, text = "Reset", command = reset, font = ("Arial",20), bg = "#cccccc").pack(padx=25, pady=25)
            Button(frame, text = "Quit", command = win.destroy, font = ("Arial",20), bg = "#cccccc").pack(padx=25, pady=25)
            Label(text = 0, bg = "#000000", fg = "#ff0000", font = ("Arial",20)).place(x = 155,y = 50 * y + 10, width = (x-6) * 50, height = 50)

    class Tile:
        def __init__(self, coords):
            self.isMine = False
            self.coords = coords
            self.num = 0
            self.shown = False
            self.button = Button(relief = 'raised', borderwidth = 2, bg = "#cccccc")
            self.button.bind("<Button-1>", self.show)
            self.button.bind("<Button-3>", self.flag)
            self.flagged = False
        
        def findNum(self):
            self.num = 0
            if self.isMine:
                self.num = 9
            else:
                for i in [1, 0, -1]:
                    for j in [1, 0, -1]:
                        if self.coords[0]+i < y and self.coords[0]+i > -1 and self.coords[1]+j < x and self.coords[1]+j > -1 and board[self.coords[0]+i][self.coords[1]+j].isMine:
                            self.num += 1

        def show(self, *args):
            global firstClick
            if firstClick:
                for _ in range(mines):
                    i, j = randint(0,y-1), randint(0,x-1)
                    while (i,j) == self.coords or board[i][j].isMine:
                        i, j = randint(0,y-1), randint(0,x-1)
                    board[i][j].isMine = True
                for i in board:
                    for j in i:
                        j.findNum()
                firstClick = False
            if self.flagged:
                return 0
            if self.isMine:
                self.button.config(image = mineIcon)
                self.button.image = mineIcon
                gameOver()
                return 0
            self.shown = True
            if self.num == 0:
                Label(text = "", borderwidth = 1, relief = "solid", bg = "#eeeeee").place(y = (self.coords[0])*50+5, x = (self.coords[1])*50+5, width = 50, height = 50)
                for i in [1, 0, -1]:
                    for j in [1, 0, -1]:
                        if self.coords[0]+i < y and self.coords[0]+i > -1 and self.coords[1]+j < x and self.coords[1]+j > -1 and not board[self.coords[0]+i][self.coords[1]+j].shown:
                            board[self.coords[0]+i][self.coords[1]+j].show()
            else:
                label = Label(text = str(self.num), borderwidth = 1, relief = "solid", bg = "#eeeeee", font = ("Arial",24), fg = getColour[self.num - 1])
                label.place(y = (self.coords[0])*50+5, x = (self.coords[1])*50+5, width = 50, height = 50)
                label.bind("<Button-2>", self.chord)
            winCheck()
        
        def flag(self, *args):
            self.flagged = True
            self.button.config(image = flagIcon)
            self.button.image = flagIcon
            self.button.bind("<Button-3>", self.unflag)
            global flagsLeft
            flagsLeft -= 1 
            Label(text = flagsLeft if flagsLeft > 0 else 0, bg = "#000000", fg = "#ff0000", font = ("Arial",20)).place(x = 155,y = 50 * y + 10, width = (x-6) * 50, height = 50)
        
        def unflag(self, *args):
            self.flagged = False
            self.button.config(image = "")
            self.button.image = ""
            self.button.bind("<Button-3>", self.flag)
            global flagsLeft
            flagsLeft += 1
            Label(text = flagsLeft if flagsLeft > 0 else 0, bg = "#000000", fg = "#ff0000", font = ("Arial",20)).place(x = 155,y = 50 * y + 10, width = (x-6) * 50, height = 50)

        def chord(self, *args):
            if self.shown and not self.flagged:
                count = 0
                for i in [1, 0, -1]:
                    for j in [1, 0, -1]:
                        if self.coords[0]+i < y and self.coords[0]+i > -1 and self.coords[1]+j < x and self.coords[1]+j > -1 and board[self.coords[0]+i][self.coords[1]+j].flagged:
                            count += 1
                if count == self.num:
                    for i in [1, 0, -1]:
                        for j in [1, 0, -1]:
                            if self.coords[0]+i < y and self.coords[0]+i > -1 and self.coords[1]+j < x and self.coords[1]+j > -1 and not board[self.coords[0]+i][self.coords[1]+j].shown and not board[self.coords[0]+i][self.coords[1]+j].flagged:
                                board[self.coords[0]+i][self.coords[1]+j].show()
        
    for i in range(x):
        for j in range(y):
            board[j][i] = Tile((j,i))
            board[j][i].button.place(y = (j)*50+5, x = (i)*50+5, width = 50, height = 50)
    
    global flagsLeft
    flagsLeft = mines
    Label(text = flagsLeft, bg = "#000000", fg = "#ff0000", font = ("Arial",20)).place(x = 155,y = 50 * y + 10, width = (x-6) * 50, height = 50)
            
    win.mainloop()

if __name__ == "__main__":
    main()
