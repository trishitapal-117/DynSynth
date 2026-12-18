from analyzer import analyze_cnf

print("===== ADAPTIVE DPSYNTH =====")

clauses = [
    ["a", "b"],
    ["-a", "c"]
]

result = analyze_cnf(clauses)

print("\nCNF ANALYSIS RESULTS")

for key, value in result.items():
    print(key, ":", value)


