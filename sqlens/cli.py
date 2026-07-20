import click
from sqlens.analyzer.explain_parser import parse_explain
from sqlens.analyzer.antipatterns import detect_antipatterns
from sqlens.analyzer.suggestions import generate_suggestions
from sqlens.connectors import get_connector
from sqlens.web.app import app

@click.group()
def cli():
    pass

@cli.command()
@click.argument('query')
@click.option('--db', required=True, help='Database connection string')
def analyze(query, db):
    connector = get_connector(db)
    explain_data = connector.explain(query)
    parsed = parse_explain(explain_data)
    
    click.echo("=== EXPLAIN Tree ===")
    click.echo(parsed)
    
    antipatterns = detect_antipatterns(query, parsed)
    if antipatterns:
        click.echo("\n=== Anti-Patterns Detected ===")
        for ap in antipatterns:
            click.echo(f"- {ap}")
            
    suggestions = generate_suggestions(query, parsed)
    if suggestions:
        click.echo("\n=== Suggestions ===")
        for s in suggestions:
            click.echo(f"- {s}")

@cli.command()
@click.option('--db', required=True, help='Database connection string')
@click.option('--slow-threshold', default='100ms', help='Slow query threshold')
def watch(db, slow_threshold):
    click.echo(f"Watching for slow queries on {db} (threshold: {slow_threshold})...")
    # Stub for watch

@cli.command()
@click.option('--port', default=8080, help='Port to run the web UI on')
def serve(port):
    app.run(port=port, debug=True)

if __name__ == '__main__':
    cli()
