# Edgar's forest: one function, five trees.
import zm801


def draw_tree(x, height):
    """An orange trunk with a green crown."""
    top = 90 - height  # y grows downwards
    zm801.rect(x - 2, top, 4, height, 6,
               fill=True)
    zm801.circle(x, top, 8, 2, fill=True)


zm801.screen()
draw_tree(20, 20)
draw_tree(50, 30)
draw_tree(80, 25)
draw_tree(110, 35)
draw_tree(140, 15)
print("5 trees planted")
