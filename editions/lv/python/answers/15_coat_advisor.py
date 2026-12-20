# Mēteļa padomdevējs: vispirms apģērbs,
# tad atsevišķs jautājums par lietu.
temperatura = int(input())
lij = input() == "jā"

if temperatura < 5:
    padoms = "ziemas mētelis"
elif temperatura < 13:
    padoms = "jaka"
else:
    padoms = "T krekls"

if lij:
    padoms = padoms + " un lietussargs"

laiks = "lietus" if lij else "sauss"
print(f"{temperatura} grādi, {laiks}:",
      padoms + ".")
