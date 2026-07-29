# Task Tracker CLI & Web App

A lightweight command-line and web-based task tracker written in Python. This application allows you to manage your daily tasks efficiently by storing them in a local database.

## 1. Overview
This is a lightweight Task Tracker application designed to run directly from the command-line interface (CLI) or through a graphical web browser interface. The project was built using Python and the Flask framework to manage daily tasks efficiently, with all data persistence handled through a local database using SQLAlchemy.

## 2. Setup
To get this project running on your machine, follow these steps:

1. **Clone the repository** (or download the source files).
2. **Ensure you have Python installed** (this project requires Python 3.6+).
3. **Open your terminal** and navigate to the project directory.
4. **Install the required dependencies**:
   ```bash
   pip install Flask Flask-SQLAlchemy Flask-Migrate Flask-WTF
   ```
5. **Initialize the database**:
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

### Running The Application (CLI)
You can run the application directly from your terminal using the following command structure:

`python main.py <command> [arguments]`

### Running The Application (Web)
You can start the web server to access the graphical interface:

`flask run`

> **Note:** Once the server is running, open your browser and navigate to `http://127.0.0.1:5000/`.

## 3. Usage
You can manage your tasks using the following CLI commands:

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

python main.py list
# Output: 
# id: 1, description: Buy groceries, status: to do

python main.py update 1 "Buy groceries and cook dinner"
python main.py mark_in_progress 1

# List only 'to do' tasks
python main.py list todo

# Delete a task
python main.py delete 1
```

## 5. Troubleshooting

If you encounter any issues, here are the most common solutions:

- **"No such table":** The application relies on a database. Ensure you have run the database migration commands (`flask db upgrade`) before starting the app for the first time.
- **App Context Errors:** SQLAlchemy operations require the Flask app context. If you modify the CLI, ensure any new database queries are wrapped inside a `with app.app_context():` block.
- **Argument errors:** Always ensure you provide the required arguments (e.g., provide both an ID and a description for the `update` command).

## 6. Built With
This project was built using **Python**, relying on the following frameworks and modules:

- `Flask`: Used for web routing and the application backend.
- `Flask-SQLAlchemy`: Used as the ORM for data persistence and storing tasks in a database.
- `Flask-Migrate`: Used for handling database migrations.
- `Flask-WTF`: Used for rendering and validating web forms.
- `sys`: Used for handling command-line arguments.

## 7. Technical Notes

**Data Persistence Strategy**

You may notice that the application wraps its operations in an `app_context()` and immediately calls `db.session.commit()`. 
This approach was chosen deliberately to prioritize **data safety** and cross-compatibility. By immediately committing changes to the database after every command, the application prevents data loss. Furthermore, using the same SQLAlchemy configuration for both the CLI and Flask routes ensures that any task added via the terminal is instantly visible on the web interface, and vice versa.