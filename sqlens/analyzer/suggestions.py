import re

def generate_suggestions(query, parsed_explain):
    suggestions = []
    q = query.lower()
    
    # Very basic missing index suggestion based on WHERE clause
    if "where" in q:
        parts = q.split("where")[1].split(" ")
        # Try to find the column name
        for p in parts:
            p = p.strip()
            if p and p not in ('=', '>', '<', 'like', 'in', 'and', 'or', 'not'):
                # Heuristic: might be a column
                if p.isalnum():
                    suggestions.append(f"Consider adding an index: CREATE INDEX idx_col ON table_name ({p});")
                break
                
    if not suggestions:
        suggestions.append("Query looks optimal or requires deeper schema knowledge to suggest indexes.")
        
    return suggestions
