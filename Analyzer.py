def analyze_cnf(clauses):
    variables = set()
    positive = 0
    negative = 0

    for clause in clauses:
        for literal in clause:
            if literal.startswith("-"):
                variables.add(literal[1:])
                negative += 1
            else:
                variables.add(literal)
                positive += 1

    total_variables = len(variables)
    total_clauses = len(clauses)

    if total_variables > 0:
        ratio = total_clauses / total_variables
    else:
        ratio = 0

    return {
        "variables": total_variables,
        "clauses": total_clauses,
        "positive_literals": positive,
        "negative_literals": negative,
        "clause_variable_ratio": ratio
    }

if __name__ == "__main__":
    clauses = [["A", "-B"], ["B", "C"]]
    result = analyze_cnf(clauses)
    print(result)




