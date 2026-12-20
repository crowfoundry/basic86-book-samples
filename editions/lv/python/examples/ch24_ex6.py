pazinojums = "pulciņš būs ceturtdien četros"
vardi = pazinojums.split()
print(vardi, len(vardi))
print("-".join(vardi))
print(pazinojums.replace("četros", "piecos"))
print(pazinojums.count("u"),
      pazinojums.find("cet"))
print(pazinojums.startswith("pulciņš"))
