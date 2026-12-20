tuesday = {"03", "07", "11", "01"}
thursday = {"03", "11", "07", "05", "11"}
print(len(thursday), "months on Thursday")
print("Both:", sorted(tuesday & thursday))
print("Either:", sorted(tuesday | thursday))
print("Only Tue:", sorted(tuesday - thursday))
