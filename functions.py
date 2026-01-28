FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """ Read a text file and return the list of
    todos to-do items.
    """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

# print(help(get_todos))

def write_todos(todos_agr, filepath=FILEPATH): # todos_agr local variable
    """ Write the todo items to a text file."""   #more like called as documentation string
    with open(filepath, 'w') as file:
        file.writelines(todos_agr)

# this one mainly for testing purpuse for diferent output
"""
print(__name__)

if __name__ == "__main__":
    print(__doc__)
    print(__file__)
    print(get_todos())

"""