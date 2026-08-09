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
def done(index):
  todos = load_todos()
  todos[index - 1]["done"] = True
  save_todos(todos)
  print(f"Marked #{index} as done")
def remove(index):
  todos = load_todos()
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
  elif command == "done" and len(sys.argv) > 2:
    done(int(sys.argv[2]))
  elif command == "rm" and len(sys.argv) > 2:
    remove(int(sys.argv[2]))
  elif command == "list":
    list_todos()
  else:
    print("Usage: python todo.py [add \"task\" | done N | rm N | list]")
if __name__ == "__main__":
  main()
