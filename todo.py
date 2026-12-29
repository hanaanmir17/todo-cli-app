"""A simple command-line to-do list manager backed by a JSON file."""
import json
import sys
from pathlib import Path
DB_FILE = Path("todos.json")
def load_todos():
  if DB_FILE.exists():
    return json.loads(DB_FILE.read_text())
  return []
def save_todos(todos):
  DB_FILE.write_text(json.dumps(todos, indent=2))
def add(text):
  todos = load_todos()
  todos.append({"text": text, "done": False})
  save_todos(todos)
  print(f"Added: {text}")
def task_exists(todos, index):
  if 1 <= index <= len(todos):
    return True
  print(f"No task #{index}")
  return False
def done(index):
  todos = load_todos()
  if not task_exists(todos, index):
    return
  todos[index - 1]["done"] = True
  save_todos(todos)
  print(f"Marked #{index} as done")
def remove(index):
  todos = load_todos()
  if not task_exists(todos, index):
    return
  removed = todos.pop(index - 1)
  save_todos(todos)
  print(f"Removed: {removed['text']}")
def list_todos():
  todos = load_todos()
  if not todos:
    print("No todos yet. Add one with: python todo.py add \"task\"")
    return
  for i, todo in enumerate(todos, start=1):
    mark = "x" if todo["done"] else " "
    print(f"[{mark}] {i}. {todo['text']}")
def main():
  if len(sys.argv) < 2:
    list_todos()
    return
  command = sys.argv[1]
  if command == "add" and len(sys.argv) > 2:
    add(" ".join(sys.argv[2:]))
  elif command in ("done", "rm") and len(sys.argv) > 2:
    try:
      index = int(sys.argv[2])
    except ValueError:
      print(f"'{sys.argv[2]}' is not a task number")
      return
    if command == "done":
      done(index)
    else:
      remove(index)
  elif command == "list":
    list_todos()
  else:
    print("Usage: python todo.py [add \"task\" | done N | rm N | list]")
if __name__ == "__main__":
  main()
