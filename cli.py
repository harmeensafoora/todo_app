from functions import get_input, read_todos, write_todos, get_time

while True:

    get_time()
    user_input = get_input()
    if user_input.startswith("add"):
        todo = user_input[4:]
        todos = read_todos()
        if todo.strip() == '':
            print("Enter Some Todo")
        # todo = todo.capitalize()
        # while todo not in todos:
        else:
            todos.append(todo+'\n')
            write_todos(todos)
            # with open('todos.txt','w') as file:
            #     file.writelines(todos)

    elif user_input.startswith("show"):
        todos = read_todos()

        for i,todo in enumerate(todos):
            todo = todo.strip('\n')
            print(f"{i+1}.{todo}")

    elif user_input.startswith("edit"):
        try:
            change_index = int(user_input[5:])
            change_index = change_index - 1

            todos = read_todos()
            new_todo = input("enter new todo: ")
            todos[change_index] = new_todo.capitalize()
            print("Here is new things", todos)
            write_todos(todos)
        except ValueError:
            print("Invalid Command")
            continue

    elif user_input.startswith("complete"):
        try:
            completed_todo = int(user_input[9:])
            todos = read_todos()
            done_todo = todos[completed_todo-1].strip('\n')
            todos.pop(completed_todo - 1)
            write_todos(todos)
            print(f"{done_todo} completed!")
        except IndexError:
            print("Invalid Input")
            continue

    elif user_input.startswith("exit"):
        break

    else:
        print("Invalid Command")