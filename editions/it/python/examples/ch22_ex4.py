def scheda(nome, mittente="il club",
           larghezza=24):
    print("-" * larghezza)
    print(f"Buon compleanno, {nome}!")
    print(f"Firmato: {mittente}.")

scheda("Lina")
scheda(larghezza=16, mittente="Edgar",
       nome="Option")
