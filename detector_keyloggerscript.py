import ast

def detect_keylogger(filename):
    with open(filename, "r") as file:
        tree = ast.parse(file.read())

    suspicious_keywords = ["pynput", "keyboard", "Listener",
                           "on_press", "on_release", "keystrokes.txt"]

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if any(word in alias.name for word in suspicious_keywords):
                    print(f"Suspicious import: {alias.name}")

        elif isinstance(node, ast.Str):
            if any(word in node.s for word in suspicious_keywords):
                print(f"Suspicious string: {node.s}")

detect_keylogger("keyloggerscript.py")