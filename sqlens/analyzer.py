import sqlparse
from sqlparse.sql import IdentifierList, Identifier, Where, Comparison, Function
from sqlparse.tokens import Keyword, DML

class QueryAnalyzer:
    def __init__(self, query):
        self.raw_query = query
        self.parsed = sqlparse.parse(query)[0] if query else None
    
    def format_query(self):
        if not self.parsed:
            return ""
        return sqlparse.format(self.raw_query, reindent=True, keyword_case='upper')
        
    def analyze(self):
        if not self.parsed:
            return {"error": "Empty or invalid query"}
        
        warnings = []
        suggestions = []
        indexes = []
        
        # Check for SELECT *
        if self._has_select_star():
            warnings.append("Using SELECT * is inefficient. Select only the columns you need.")
            suggestions.append("Replace * with specific column names.")
            
        # Check for missing WHERE
        if not self._has_where_clause():
            warnings.append("Query lacks a WHERE clause, which may result in a full table scan.")
            
        # Extract tables and columns for index suggestions
        where_cols = self._extract_where_columns()
        for table, col in where_cols:
            indexes.append(f"CREATE INDEX idx_{table}_{col} ON {table}({col});")
            
        # Check for inefficient LIKE '%...%'
        if self._has_leading_wildcard():
            warnings.append("Using LIKE with a leading wildcard ('%...') prevents index usage.")
            
        return {
            "warnings": warnings,
            "suggestions": suggestions,
            "recommended_indexes": list(set(indexes))
        }
        
    def _has_select_star(self):
        for token in self.parsed.tokens:
            if token.ttype is Keyword and token.value.upper() == 'SELECT':
                continue
            if token.ttype is sqlparse.tokens.Wildcard or str(token).strip() == '*':
                return True
            if isinstance(token, IdentifierList):
                for iden in token.get_identifiers():
                    if str(iden).strip() == '*':
                        return True
        return False
        
    def _has_where_clause(self):
        for token in self.parsed.tokens:
            if isinstance(token, Where):
                return True
        return False

    def _extract_where_columns(self):
        columns = []
        tables = []
        from_seen = False
        for token in self.parsed.tokens:
            if from_seen:
                if isinstance(token, Identifier):
                    tables.append(str(token.get_real_name()))
                elif isinstance(token, IdentifierList):
                    for iden in token.get_identifiers():
                        tables.append(str(iden.get_real_name()))
                from_seen = False
            if token.ttype is Keyword and token.value.upper() == 'FROM':
                from_seen = True
                
        table_name = tables[0] if tables else "unknown_table"
        
        for token in self.parsed.tokens:
            if isinstance(token, Where):
                for child in token.tokens:
                    if isinstance(child, Comparison):
                        left = child.left
                        if isinstance(left, Identifier):
                            col_name = str(left.get_real_name())
                            columns.append((table_name, col_name))
        return columns
        
    def _has_leading_wildcard(self):
        for token in self.parsed.tokens:
            if isinstance(token, Where):
                if "'%" in str(token):
                    return True
        return False
