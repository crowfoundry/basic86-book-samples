def kort(namn, avsandare="klubben", bredd=24):
    print("-" * bredd)
    print(f"Grattis på födelsedagen, {namn}!")
    print(f"Från {avsandare}.")

kort("Lina")
kort(bredd=16, avsandare="Edgar",
     namn="Option")
