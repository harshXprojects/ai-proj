import argparse
from agent.analyzer import run_agent
from agent.docker_tools import get_containers
from rich.console import Console

console = Console()

def main():
    parser = argparse.ArgumentParser(description="Docker AI Agent")
    parser.add_argument("--container", help="Container name to analyze")
    parser.add_argument("--dockerfile", default="./Dockerfile", help="Path to Dockerfile")
    parser.add_argument("--list", action="store_true", help="List running containers")
    args = parser.parse_args()

    if args.list:
        containers = get_containers()
        for c in containers:
            console.print(f"[green]{c.name}[/green] — {c.status}")
        return

    if args.container:
        run_agent(args.container, args.dockerfile)
    else:
        console.print("[red]Please provide a container name. Use --list to see running containers[/red]")

if __name__ == "__main__":
    main()