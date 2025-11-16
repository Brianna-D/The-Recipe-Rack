# a121_catch_a_turtle.py
#-----import statements-----
import turtle as trtl
import random as rand
import leaderboard as lb

#-----game configuration----
score = 0
colors = ["red", "blue", "pink", "grey", "black", "white", "orange", "purple"]
sizes = [0.5, 1, 1.5, 2, 2.5, 3]

# leaderboard variables
leaderboard_file_name = "a122_leaderboard.txt"
player_name = input ("Type in your name: ")

#-----initialize turtle-----
turtle_fillcolor = "green"
turtle_size = 2
turtle_shape = "turtle"

turtle = trtl.Turtle()

turtle.fillcolor(turtle_fillcolor)
turtle.shapesize(turtle_size)
turtle.shape(turtle_shape)

score_writer = trtl.Turtle()
score_writer.penup()
score_writer.goto(-200, 200)
score_writer.pendown()

font_setup = ("Arial", 20, "normal")

counter =  trtl.Turtle() 
counter.penup()
counter.goto(-200,150)
counter.pendown()
timer = 5
counter_interval = 1000   #1000 represents 1 second
timer_up = False

#-----game functions--------
def turtle_clicked (x,y):
    timer_up
    if timer_up == False:
       update_score()
       add_colors()
       change_size()
       change_position()
    else:
       turtle.hideturtle()

def change_position():
    new_xpos = rand.randint(-200,200)
    new_ypos = rand.randint(-150,150)
    turtle.penup()
    turtle.hideturtle()
    turtle.goto(new_xpos, new_ypos)
    turtle.pendown()
    turtle.showturtle()

def update_score():
    global score
    score += 1
    score_writer.clear()
    score_writer.write(score, font=font_setup)

def countdown():
  global timer, timer_up
  counter.clear()
  if timer <= 0:
    counter.write("Time's Up", font=font_setup)
    timer_up = True
    manage_leaderboard()
  else:
    counter.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    counter.getscreen().ontimer(countdown, counter_interval) 

def add_colors():
   turtle.fillcolor(rand.choice(colors))
   turtle.stamp()
   turtle.fillcolor(turtle_fillcolor)

def change_size():
   turtle.shapesize(rand.choice(sizes))

def manage_leaderboard():

  global score
  global turtle

  # get the names and scores from the leaderboard file
  leader_names_list = lb.get_names(leaderboard_file_name)
  leader_scores_list = lb.get_scores(leaderboard_file_name)

  # show the leaderboard with or without the current player
  if (len(leader_scores_list) < 5 or score >= leader_scores_list[4]):
    lb.update_leaderboard(leaderboard_file_name, leader_names_list, leader_scores_list, player_name, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list, turtle, score)

  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, turtle, score)

# -----events----------------
wn = trtl.Screen()
wn.bgcolor("yellow")
wn.ontimer(countdown, counter_interval) 
turtle.onclick(turtle_clicked)
wn.mainloop()