def escape(text):
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")

def bold(text):
    parts = text.split("*")
    result = parts[0]
    for i in range(1, len(parts)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        result += tag + parts[i]
    return result

in_list = False
while True:
    try:
        line = input()
    except EOFError:
        break
    text = bold(escape(line))
    if line.startswith("- "):
        if not in_list:
            print("<ul>")
            in_list = True
        print(f"  <li>{text[2:]}</li>")
        continue
    if in_list:
        print("</ul>")
        in_list = False
    if line.startswith("# "):
        print(f"<h1>{text[2:]}</h1>")
    elif line != "":
        print(f"<p>{text}</p>")
