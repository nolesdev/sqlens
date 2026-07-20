from flask import Flask, render_template, request, jsonify
from sqlens.connectors import get_connector
from sqlens.analyzer.explain_parser import parse_explain
from sqlens.analyzer.antipatterns import detect_antipatterns
from sqlens.analyzer.suggestions import generate_suggestions

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_query():
    data = request.json
    query = data.get('query', '')
    db_conn = data.get('db', '')
    
    if not query or not db_conn:
        return jsonify({"error": "Query and DB connection string required."}), 400
        
    try:
        connector = get_connector(db_conn)
        explain_data = connector.explain(query)
        parsed = parse_explain(explain_data)
        antipatterns = detect_antipatterns(query, parsed)
        suggestions = generate_suggestions(query, parsed)
        
        return jsonify({
            "explain": parsed,
            "antipatterns": antipatterns,
            "suggestions": suggestions
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=8080, debug=True)
