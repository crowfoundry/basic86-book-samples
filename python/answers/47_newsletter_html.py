# The newsletter machine: Club Markup in,
# HTML out.
paragraph = []  # lines of the open paragraph
items = []      # items of the open list


def escape(text):
    # & first, or &lt; would become &amp;lt;
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;")
    return text.replace(">", "&gt;")


def bold(text):
    # between the 1st and 2nd * is bold,
    # between the 3rd and 4th, and so on
    parts = text.split("*")
    result = parts[0]
    for i in range(1, len(parts)):
        tag = "<b>" if i % 2 == 1 else "</b>"
        result += tag + parts[i]
    return result


def inline(text):
    return bold(escape(text))


def close():
    """Finishes an open paragraph or list."""
    if len(paragraph) > 0:
        text = inline(" ".join(paragraph))
        print(f"<p>{text}</p>")
        paragraph.clear()  # empty, same list
    if len(items) > 0:
        print("<ul>")
        for item in items:
            print(f"  <li>{inline(item)}</li>")
        print("</ul>")
        items.clear()


while True:
    try:
        line = input()
    except EOFError:
        break
    if line == "":
        close()
    elif line.startswith("# "):
        close()
        print(f"<h1>{inline(line[2:])}</h1>")
    elif line.startswith("## "):
        close()
        print(f"<h2>{inline(line[3:])}</h2>")
    elif line.startswith("- "):
        if len(paragraph) > 0:
            close()
        items.append(line[2:])
    else:
        if len(items) > 0:
            close()
        paragraph.append(line)
close()  # the text may end inside a list
