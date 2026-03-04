import turtle as trtl
import random as rand
wn = trtl.Screen()
wn.bgcolor("black")
#initializing
counter_interval = 1000
timer = 10
timer_up = False
target_list = []
projectile_list = []
color_list = ["purple","red","green","blue","magenta","darkblue"]
player_x = 0
player_y = -200
t_x = -450
t_y = 200
projectile_collision = False
target_row = 1
player_score = 0
target_color = "grey"
#Functions
def draw_target(active_target):
    global t_x,t_y,i,target_row,target_color
    active_target.color(target_color)
    active_target.up()
    active_target.goto(t_x,t_y)
    t_x += 100
    if(i == (target_row * 10)):
        t_y = t_y - 50
        t_x = -450
        target_row = target_row + 1
        target_color = color_list.pop()

    
        
    i += 1
    print(i)

def move_right():
    if (timer_up):
        print("")
    else:
        global player_y,player_x
        player_x = player.xcor()
        player_y = player.ycor()
        player_x = player_x + 20
        player.goto(player_x,player_y)


def move_left():
    if (timer_up):
        print("")
    else:
        global player_y,player_x
        x = player.xcor()
        y = player.ycor()
        player_x = player_x - 20
        player.goto(player_x,player_y)


def shoot():
    if (timer_up):
        print("")
    else:
        global projectile_collision
        projectile_collision = False
        projectile = trtl.Turtle(shape = "arrow")
        projectile.color("white")
        projectile_list.append(projectile)
        projectile.ht()
        projectile.speed(0)
        projectile.up()
        projectile.goto (player_x,player_y)
        projectile.seth(90)
        projectile.showturtle()
        projectile.speed(2)
        if (projectile_collision):
            print("hit")
        else:
            for move in range (50):
                if(projectile_collision):
                    target_hit()
                    projectile_list.remove(projectile)
                    projectile.ht()
                    target_list.remove(target_list[target_number])
                projectile.forward(8)
                check_collision(projectile)

                
        projectile.ht()
    


def check_collision(bullet):
    global projectile_collision,target_number
    bullet_num = projectile_list.index(bullet)
    projectile_collision = False
    for target in target_list:
        if(abs(projectile_list[bullet_num].xcor()-target.xcor()) <= 20 and abs(projectile_list[bullet_num].ycor()-target.ycor()) <= 20 ):
            projectile_collision = True
            target_number = target_list.index(target)



def target_hit():
    global target_number,player_score
    target_list[target_number].color("green")
    player_score = player_score + 10
    target_list[target_number].ht()
    score.clear()
    score.write(player_score, font=("Ariel", 30, "bold"))

def countdown():
    global timer, timer_up
    counter.clear()
    if (timer<=0):
        timer_up = True
        counter.write("Time's Up", font=("Ariel", 30, "bold") )
  
    else:
        counter.write("Timer: "+ str(timer),font=("Ariel", 30, "bold") )
        timer -= 1
        counter.getscreen().ontimer(countdown, counter_interval)

#create targets

for i in range (51):
    target = trtl.Turtle(shape = "circle")
    target.speed(0)
    draw_target(target)
    target_list.append(target)
    i += 1
print(target_list[1])

#create player
image = "cartoon_space_ship.gif"
wn.addshape(image)
player = trtl.Turtle(shape = image)
player.up()
player.goto(0,-200)

#scrore
score = trtl.Turtle()
score.color("white")
score.up()
score.turtlesize(5)
score.ht()
score.goto(200,300)
score.write(player_score, font=("Ariel", 30, "bold"))
if (timer_up):
    score.goto(0,-200)
    score.write("Final Score " + player_score, font=("Ariel", 60, "bold"))

#counter
counter = trtl.Turtle()
counter.color("white")
counter.speed(0)
counter.up()
counter.ht()
counter.goto(-200,300)

#player input
wn.onkeypress(shoot,"space")
wn.onkeypress(move_right,"Right")
wn.onkeypress(move_left,"Left")
wn.ontimer(countdown,counter_interval)
wn.listen()
wn.mainloop()