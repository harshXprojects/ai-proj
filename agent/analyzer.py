from agent.docker_tools import get_logs, read_dockerfile, get_containers
from agent.ollama_brain import analyze
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint

console = Console()

def run_agent(container_name, dockerfile_path="./Dockerfile"):
    console.print("\n[bold blue]Docker AI Agent Starting...[/bold blue]\n")

    # step 1 collect data
    console.print("[yellow]Fetching container logs...[/yellow]")
    logs = get_logs(container_name)

    console.print("[yellow]Reading Dockerfile...[/yellow]")
    dockerfile = read_dockerfile(dockerfile_path)

    # step 2 analyze
    console.print("[yellow]Analyzing with AI...[/yellow]\n")
    result = analyze(logs, dockerfile)

    # step 3 display results
    if "raw_response" in result:
        console.print(Panel(result["raw_response"], title="AI Analysis"))
        return

    # errors found
    if result.get("errors_found"):
        table = Table(title="Errors Found in Logs")
        table.add_column("Error", style="red")
        for err in result["errors_found"]:
            table.add_row(err)
        console.print(table)

    # dockerfile issues
    if result.get("dockerfile_issues"):
        table = Table(title="Dockerfile Issues")
        table.add_column("Issue", style="yellow")
        for issue in result["dockerfile_issues"]:
            table.add_row(issue)
        console.print(table)

    # suggestions
    if result.get("suggestions"):
        table = Table(title="Suggestions")
        table.add_column("Improvement", style="green")
        for s in result["suggestions"]:
            table.add_row(s)
        console.print(table)

    severity = result.get("severity", "unknown")
    color = {"low": "green", "medium": "yellow", "high": "red"}.get(severity, "white")
    console.print(f"\nOverall Severity: [{color}]{severity.upper()}[/{color}]\n")