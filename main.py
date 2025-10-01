import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. States Game")

image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

states_data = pd.read_csv("50_states.csv")
all_states = states_data.state.to_list()
guessed_states = []
while len(guessed_states) < 50:
    answer = screen.textinput(title=f"{len(guessed_states)}/50 Guess the State", prompt="What is another state?").title()

    if answer == "Exit":
        missing_states = []
        for state in all_states:
            if state not in guessed_states:
                missing_states.append(state)
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
    if answer in all_states:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        selected_state = states_data[states_data.state == answer]
        t.goto(selected_state.x.item(),selected_state.y.item())
        t.write(answer, align="center", font=("Arial", 12, "bold"))
        guessed_states.append(answer)

