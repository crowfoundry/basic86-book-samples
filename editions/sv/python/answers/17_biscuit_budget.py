# Options kex: en hel dag kräver 3.
kex = 20
per_dag = 3
dag = 0

while kex >= per_dag:
    kex = kex - per_dag
    dag = dag + 1
    print(f"Dag {dag}: {kex} kvar")

print(kex, "kvar till helgen")
