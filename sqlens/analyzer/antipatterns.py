import re

def detect_antipatterns(query, parsed_explain):
    patterns = []
    q = query.lower()
    
    if "select *" in q:
        patterns.append("SELECT * used. Specify exact columns to reduce I/O and memory.")
        
    if "seq scan" in parsed_explain.lower() or "full table scan" in parsed_explain.lower():
        patterns.append("Sequential/Full Table Scan detected. Missing index?")
        
    # simplistic N+1 detection based on query structure (like WHERE id IN without limit)
    if " in " in q and "limit" not in q:
        patterns.append("Possible N+1 or large IN clause without LIMIT.")

    return patterns
