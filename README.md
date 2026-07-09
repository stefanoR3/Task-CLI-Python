# Task Tracker CLI

A lightweight command-line task tracker written in pure Python. This application allows you to manage your daily tasks efficiently by storing them in a local JSON file.

## 1. Overview
This is a lightweight Task Tracker application designed to run directly from the command-line interface (CLI). The project was built using pure Python to manage daily tasks efficiently, with all data persistence handled through a local JSON file.

## 2. Setup
To get this project running on your machine, follow these steps:

1. **Clone the repository** (or download the `main.py` file).
2. **Ensure you have Python installed** (this project requires Python 3.6+).
3. **Open your terminal** and navigate to the project directory.

### Running The Application
You can run the application directly from your terminal using the following command structure:

`python main.py <command> [arguments]`

> **Note:** This program will automatically create the database `json_file.json` the first time you run a command.

## 3. Usage
You can manage your tasks using the following commands:

| Command | Description |
| :--- | :--- |
| `add "<description>"` | Add a new task to your list |
| `update <id> "<description>"` | Update the description of an existing task |
| `delete <id>` | Remove a task by its ID |
| `mark_in_progress <id>` | Change task status to 'in progress' |
| `mark_done <id>` | Change task status to 'done' |
| `list` | Show all your tasks |
| `list todo` | List only tasks with 'to do' status |
| `list in_progress` | List only tasks with 'in progress' status |
| `list done` | List only tasks with 'done' status |

> **Note:** Make sure to put the description in quotes if it contains spaces.

## 4. Examples

### Add And List Tasks
```bash
python main.py add "Buy groceries"
# Output: task added

python main.py list
# Output: 
# {'id': 0, 'description': 'Buy groceries', 'status': 'to do'}

python main.py update 0 "Buy groceries and cook dinner"
python main.py mark_in_progress 0
# Output: status changed!

# List only 'to do' tasks
python main.py list todo
# Output: [{'id': 1, 'description': 'Read a book', 'status': 'to do'}]

# Delete a task
python main.py delete 0
# Output: task with id: 0 deleted!
```

## 5. Troubleshooting

If you encounter any issues, here are the most common solutions:

- **"File not found":** The application creates `json_file.json` automatically on the first run. Ensure you have write permissions in the folder where the script is located.
- **Invalid ID:** If you try to update, delete, or change the status of a task using an ID that doesn't exist, the program will inform you that the task was not found.
- **Argument errors:** Always ensure you provide the required arguments (e.g., provide both an ID and a description for the `update` command).

## 6. Built With
This project was built using **pure Python**, relying only on the following built-in modules:

- `sys`: Used for handling command-line arguments and managing system exits.
- `json`: Used for data persistence and storing tasks in a local file.

*No external dependencies or third-party libraries were required.*

## 7. Technical Notes

**Data Persistence Strategy**

You may notice that the application opens, reads, and writes to the json file within every single function operation, rather than loading the data into memory once at startup and saving it at the end.
This approach was chosen deliberately to prioritize **data safety**. By immediately writing changes to the disk after every command, the application prevents data loss in the event of an unexpected crash or system failure.



