import json

def parse_explain(explain_output):
    # Simply formats the explain output into a structured string tree
    if not explain_output:
        return "No EXPLAIN data available."
        
    tree = []
    for line in explain_output:
        tree.append(f"|-- {line}")
    return "\n".join(tree)
