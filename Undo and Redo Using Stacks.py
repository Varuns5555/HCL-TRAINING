
undo_stack = []
redo_stack = []

text = ""

def type_text(new_text):
    global text

    undo_stack.append(text)
    text = text + new_text
    redo_stack.clear()

def undo():
    global text

    if undo_stack:
        redo_stack.append(text)
        text = undo_stack.pop()

def redo():
    global text

    if redo_stack:
        undo_stack.append(text)
        text = redo_stack.pop()


type_text("Hello")
type_text(" World")

print("Current:", text)

undo()
print("After Undo:", text)

redo()
print("After Redo:", text)
