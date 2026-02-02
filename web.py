import streamlit as st
import Function

todos= Function.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    Function.write_todos(todos)


todos = Function.get_todos()

st.title('My Todo App')
st.subheader('This is My Todo App')
st.write("This app is to increase your productivity")


for index,todo in enumerate(todos):
    checkbox= st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        Function.write_todos(todos)
        del st.session_state[todo]
        st.rerun()


st.text_input(label=" ",placeholder="Add new todo....",
              on_change=add_todo, key='new_todo')


