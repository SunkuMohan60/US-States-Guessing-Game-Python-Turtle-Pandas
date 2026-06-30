from pydoc import text
import turtle
import pandas


screen = turtle.Screen()
screen.title("Mapping State Project")
image = "blank_states_img.gif"
screen.addshape(image)
screen.setup(width=725, height=491)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states = []

while len(guessed_states) < 50:
    answered_state = screen.textinput(title= f"{len(guessed_states)}/50 States Correct", prompt="What's another state's name?").title()
    if answered_state == "Exit":
        if answered_state not in guessed_states:
            missing_states = [state for state in all_states if state not in guessed_states]
            new_data = pandas.DataFrame(missing_states)
            new_data.to_csv("states_to_learn.csv")

        break
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
    if answered_state in all_states:
        guessed_states.append(answered_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answered_state]
        t.goto(int(state_data.x.item()), int(state_data.y.item()))
        t.write(answered_state)



