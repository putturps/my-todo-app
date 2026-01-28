import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)

st.title("My Todo App")
st.subheader("This is my Todo app.")
st.write("This app is to increase your productivity.")

for index, todo in enumerate(functions.get_todos()):
    checkbox = st.checkbox(todo, key = todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Add new todo...",
              on_change=add_todo, key="new_todo")

#to publish and make this app available for everone.. I created new project web_app1
# copied functions.py, web.py and todos.txt to new project
# streamlit run web.py run this in Terminal
# pip freeze > requirements.txt - create a requirement .txt make sure no typo errors
# enable the version control from tool menu
# createa a new repository and name it and select the public or priv
# copy the https://github.com/putturps/my-todo-app.git
# add it Git --> Manage remote + add + new url https://github.com/putturps/my-todo-app.git
# Commit and make sure you have all the files needed for this project

#