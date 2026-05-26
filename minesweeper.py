import turtle as t
import random
t.penup()
t.tracer(0, 0)
t.hideturtle()
t.title("minesweeper")

t.setup(400, 400)
grid=[] #set up the grid
for x in range(10):
    for y in range(10):
        grid.append({
            "x":(x*20)-100,
            "y":(y*20)-100, #x and y postitions
            "mine":0, #mines
            "number":0, # number
            "opened":0
        })
win=0
def setup():
    global grid, win
    grid=[] #set up the grid
    for x in range(10):
        for y in range(10):
            grid.append({
                "x":(x*20)-100,
                "y":(y*20)-100, #x and y postitions
                "mine":0, #mines
                "number":0, # number
                "opened":0
            })
    m=10
    
    mines=[]
    for i in range(20): #number of mines
        mines.append({
            "x":((random.randint(1,10))*20)-100,
            "y":((random.randint(1,10))*20)-100
        })
    for i in grid:
        for o in mines:
            if i["x"] == o["x"] and i["y"] == o["y"]:
                i["mine"]=1
    for i in grid:
        for o in grid:
                if o["mine"]==1:
                    o["number"]=10
                    if i["x"] == o["x"] and i["y"] == o["y"]+20 and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"] and i["y"] == o["y"]-20 and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"]+20 and i["y"] == o["y"] and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"]-20 and i["y"] == o["y"] and o["mine"]==1:
                        i["number"]+=1

                    if i["x"] == o["x"]+20 and i["y"] == o["y"]+20 and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"]-20 and i["y"] == o["y"]+20 and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"]+20 and i["y"] == o["y"]-20 and o["mine"]==1:
                        i["number"]+=1
                    if i["x"] == o["x"]-20 and i["y"] == o["y"]-20 and o["mine"]==1:
                        i["number"]+=1
        
                

setup()

def rect():
    t.setheading(0)
    t.pendown()
    for i in range(4):
        t.forward(20)
        t.right(90)
    t.penup()

def gridrender():
    global grid, win
    for i in grid:
        t.goto(i["x"], i["y"])
        if i["opened"]==1:
            t.fillcolor("white")
            t.begin_fill()
            t.goto(i["x"], i["y"])
            rect()
            t.end_fill()

            t.penup()
            
        elif i["mine"]==1:
            t.fillcolor("grey") # set to red to see mines
            t.begin_fill()
            t.goto(i["x"], i["y"])
            rect()
            t.end_fill()
        else:
            t.fillcolor("gray")
            t.begin_fill()
            t.goto(i["x"], i["y"])
            rect()
            t.end_fill()

    for i in grid:
        if i["opened"]==1:
            t.goto(i["x"]+5, i["y"]-15)
            if i["number"]!=0:
                x= i["number"]
                x=int(x)
                t.write(x)
    count=0
    for i in grid:
        if i["opened"]==1:
            count+= 1
        elif i["mine"]==1:
            count+=1
    if count==100:
        win=1
    elif win== 2:
        pass
    if win==1:
        t.goto(0, 120)
        t.write("YOU WON\nclick to play again")
    elif win== 2:
        t.goto(0, 120)
        t.write("YOU lost\nclick to play again")


        
def click(x, y):
    global grid, win
    if win !=0:
        setup()
        win=0
        return
    for i in grid:

        if i["x"] < x < i["x"]+20 and i["y"]-20 < y < i["y"]+0:

            if i["mine"] == 1:
                win=2

            else:

                i["opened"] = 1

                changed = 1

                while changed == 1:

                    changed = 0

                    for current in grid:

                        if current["opened"] == 1 and current["number"] == 0:

                            for o in grid:

                                if current["x"] == o["x"] and current["y"] == o["y"]+20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"] and current["y"] == o["y"]-20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]+20 and current["y"] == o["y"]:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]-20 and current["y"] == o["y"]:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]+20 and current["y"] == o["y"]+20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]-20 and current["y"] == o["y"]+20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]+20 and current["y"] == o["y"]-20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1

                                if current["x"] == o["x"]-20 and current["y"] == o["y"]-20:
                                    if o["opened"] == 0 and o["mine"] == 0:
                                        o["opened"] = 1
                                        changed = 1
    
        
t.onscreenclick(click)
def mainloop():
    t.clear()
    gridrender()
    t.update()
    t.ontimer(mainloop, 50)

mainloop()
t.mainloop()
