# TASK: The newsletter machine
# POINTS: 20
# BOOK: 39
# GOAL: Translate Club Markup to HTML. A line starting with "# " is <h1>, "##
# " is <h2>, "- " lines make one <ul> with <li> items, and other lines
# are joined into a <p> until a blank line. *word* becomes <b>word</b>,
# and & < > become &amp; &lt; &gt;. Read until the input ends.
# INPUT:
# # Club news
# 
# The ZM-801 can *draw* now.
# Come on Thursday.
# 
# ## Bring
# - yarn
# - squared paper
# - biscuits for Option
# 
# Tea & biscuits <after> the club.
# END
# EXPECT:
# <h1>Club news</h1>
# <p>The ZM-801 can <b>draw</b> now. Come on Thursday.</p>
# <h2>Bring</h2>
# <ul>
#   <li>yarn</li>
#   <li>squared paper</li>
#   <li>biscuits for Option</li>
# </ul>
# <p>Tea &amp; biscuits &lt;after&gt; the club.</p>
# END
# The newsletter machine
while True:
    try:
        line = input()
    except EOFError:
        break
    if line.startswith("# "):
        print(f"<h1>{line[2:]}</h1>")
    # TODO: ## headings, lists, paragraphs joined
    # until a blank line, *bold*, and & < >.
