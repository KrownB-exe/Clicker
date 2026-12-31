from tkinter import *
import random
cpc = 1 #clicks per cookie
c = 0 #cookies
gold_c = 0 #cookies von gold
ci = 0 #cookies insgesammt
hs = 0 #heighscore
clicks = 0 #clicks halt lol
gold_clicks = 0 #glod clicks sinds halt ka
u1 = 0 #upgrade 1
u2 = 0 #upgrade 1
u3 = 0 #upgrade 3
u4 = 0 #upgrade 4
u5 = 0 #upgrade 5
u6 = 0 #upgrade 6
u7 = 0 #upgrade 7
gt = 0 #gold test
def buttonC():
    global c
    global hs
    global clicks
    global ci
    clicks += 1
    labelclicks.config(text="Clicks: " + str(clicks))
    c += cpc
    ci += cpc
    labelC.config(text=str(c))
    labelCI.config(text="All coockies: " + str(ci))
    if c > hs:
        hs = c
        labelHS.config(text="Heightsrore:" + str(c))
    labelnote.config(fg="green", text="+" + str(cpc))
    labelnote.place(x=700, y=200, width=300, height=50)
    tkx.after(500, labelnote.place_forget)
def buttonU1():
    global cpc
    global u1
    global c
    if c > 19 and u1 == 0:
        cpc += 1
        buttonup1.config(fg="red")
        u1 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 20
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU2():
    global cpc
    global u2
    global c
    if c > 99 and u2 == 0:
        cpc += 3
        buttonup2.config(fg="red")
        u2 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 100
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU3():
    global cpc
    global u3
    global c
    if c > 799 and u3 == 0:
        cpc += 5
        buttonup3.config(fg="red")
        u3 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 800
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU4():
    global cpc
    global u4
    global c
    if c > 1999 and u4 == 0:
        cpc += 10
        buttonup4.config(fg="red")
        u4 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 2000
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU5():
    global cpc
    global u5
    global c
    if c > 6999 and u5 == 0:
        cpc += 20
        buttonup5.config(fg="red")
        u5 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 7000
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU6():
    global cpc
    global u6
    global c
    if c > 14999 and u6 == 0:
        cpc += 60
        buttonup6.config(fg="red")
        u6 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 15000
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def buttonU7():
    global cpc
    global u7
    global c
    if c > 39999 and u7 == 0:
        cpc += 150
        buttonup7.config(fg="red")
        u7 = 1
        labelcpc.config(text="cpc: " + str(cpc))
        c -= 40000
        labelC.config(text=str(c))
        labelnote.config(text="+" + str(cpc))
def gold_spawn():
    global gt
    gt = 0
    buttongold.place(x=random.randint(100, 1400), y=random.randint(100, 650), width=50, height=50)
    tkx.after(8000, gold_test)
def gold_click():
    global gt
    global c
    global hs
    global cpc
    global gold_clicks
    global gold_c
    global ci
    gold_clicks += 1
    labelgoldclicks.config(text="Gold-clicks: " + str(gold_clicks))
    buttongold.place_forget()
    gt = 1
    x = random.randint(20, 100)
    c += x
    ci += x
    gold_c += x
    labelgoldc.config(text="Cookies from gold: " + str(gold_c))
    labelC.config(text=str(c))
    labelCI.config(text="All coockies: " + str(ci))
    labelnote.config(fg="gold", text="+" + str(x))
    labelnote.place(x=700, y=200, width=300, height=50)
    tkx.after(500, labelnote.place_forget)
    if c > hs:
        hs = c
        labelHS.config(text="Heighsrore:" + str(c))
    tkx.after(random.randint(20000, 30000), gold_spawn)
def gold_test():
    global gt
    if gt == 0:
        buttongold.place_forget()
        tkx.after(random.randint(20000, 30000), gold_spawn)
def buttonG():
    global gt
    global c
    if c > 99999:
        gt = 1
        buttongold.place_forget()
        buttonclick.place_forget()
        buttonup1.place_forget()
        buttonup2.place_forget()
        buttonup3.place_forget()
        buttonup4.place_forget()
        buttonup5.place_forget()
        buttonup6.place_forget()
        buttonup7.place_forget()
        buttongoal.place_forget()
        labelsieg.place(x=1000, y=150, width=400, height=300)
        c -= 100000
        labelC.config(text=str(c))
def cheatmenu():
    global c
    global ci
    global hs
    x = cheat.get()
    if x.startswith("cheat_") and x.endswith("c"):
        c += int(x.split("_")[1].replace("c", ""))
        ci += int(x.split("_")[1].replace("c", ""))
        labelC.config(text=str(c))
        labelCI.config(text="All coockies: " + str(ci))
        if c > hs:
            hs = c
            labelHS.config(text="Heightsrore:" + str(c))
    cheat.delete(0, END)
tkx = Tk()
tkx.title("Coockie Clicker")
tkx.state("zoomed")
tkx.config(bg="#aabbcc")
labelC = Label(master=tkx, text=str(c), fg="blue", bg=tkx.cget("bg"), font=("arial",50))
labelC.place(x=750, y=250, width=250, height=50)
labelCI = Label(master=tkx, text="All coockies: " + str(ci), fg="black", bg="brown", font=("arial", 30))
labelCI.place(x=100, y=150, width=450, height=100)
labelcpc = Label(master=tkx, text="cpc: " + str(cpc), fg="black", bg="brown", font=("arial",30))
labelcpc.place(x=100, y=250, width=450, height=100)
labelCN = Label(master=tkx, text="Coockies:", fg="black", bg=tkx.cget("bg"), font=("arial",50))
labelCN.place(x=650, y=100, width=300, height=100)
labelHS = Label(master=tkx, text="Heighsrore:" + str(c), fg="orange", bg="brown", font=("arial",30))
labelHS.place(x=100, y=50, width=450, height=100)
labelclicks = Label(master=tkx, text="Clicks: " + str(clicks), fg="black", bg="brown", font=("arial", 30))
labelclicks.place(x=100, y=350, width=450, height=100)
labelgoldclicks = Label(master=tkx, text="Gold-clicks: " + str(gold_clicks), fg="black", bg="brown", font=("arial", 30))
labelgoldclicks.place(x=100, y=450, width=450, height=100)
labelgoldc = Label(master=tkx, text="Cookies from gold: " + str(gold_c), fg="black", bg="brown", font=("arial", 30))
labelgoldc.place(x=100, y=550, width=450, height=100)
labelnote = Label(master=tkx, text="+" + str(cpc), fg="green", bg=tkx.cget("bg"), font=("arial", 20))
labelsieg = Label(master=tkx, text="Sieg!", fg="black", bg="green", font=("arial", 50))
buttonup1 = Button(master=tkx, text="Upgrade +1cpc (20c)", fg="green", bg="grey", font=("arial", 20), command=buttonU1)
buttonup1.place(x=1000, y=50, width=400, height=50)
buttonup2 = Button(master=tkx, text="Upgrade +3cpc (100c)", fg="green", bg="grey", font=("arial", 20), command=buttonU2)
buttonup2.place(x=1000, y=140, width=400, height=50)
buttonup3 = Button(master=tkx, text="Upgrade +5cpc (800c)", fg="green", bg="grey", font=("arial", 20), command=buttonU3)
buttonup3.place(x=1000, y=230, width=400, height=50)
buttonup4 = Button(master=tkx, text="Upgrade +10cpc (2.000c)", fg="green", bg="grey", font=("arial", 20), command=buttonU4)
buttonup4.place(x=1000, y=320, width=400, height=50)
buttonup5 = Button(master=tkx, text="Upgrade +20cpc (7.000c)", fg="green", bg="grey", font=("arial", 20), command=buttonU5)
buttonup5.place(x=1000, y=410, width=400, height=50)
buttonup6 = Button(master=tkx, text="Upgrade +60cpc (15.000c)", fg="green", bg="grey", font=("arial", 20), command=buttonU6)
buttonup6.place(x=1000, y=500, width=400, height=50)
buttonup7 = Button(master=tkx, text="Upgrade +150cpc (40.000c)", fg="green", bg="grey", font=("arial", 20), command=buttonU7)
buttonup7.place(x=1000, y=590, width=400, height=50)
buttongoal = Button(master=tkx, text="Goal: 100.000c", fg="orange", bg="black", font=("arial", 20), command=buttonG)
buttongoal.place(x=1000, y=680, width=400, height=50)
buttongold = Button(master=tkx, text="c", fg="black", bg="gold", font=("arial", 20), command=gold_click)
cheat = Entry(tkx, bg="lightblue", highlightbackground="black", highlightthickness=1, font=("arial"))
cheat.place(x=150, y=700, width=300, height=50)
buttonsenden = Button(master=tkx, text="➤", fg="black", bg="blue", font=("bold", 20), command=cheatmenu)
buttonsenden.place(x=450, y=700, width=50, height=50)
kreis = Canvas(tkx, width=200, height=200, bg=tkx.cget("bg"), highlightthickness=0)
kreis.place(x=700, y=300)
kreis.create_oval(25, 10, 175, 160, fill="red")
buttonclick = Button(master=tkx, text="", bg="red", activebackground="red", font=("arial", 20), command=buttonC)
buttonclick.place(x=745, y=330, width=110, height=110)
tkx.after(random.randint(20000, 30000), gold_spawn)
tkx.mainloop()