import sys
from rich import print

def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "Carl"
    print(f"[bold green]Hello {name}[/bold green] 👋")
    print("This is running inside your uv-managed environment.")
if __name__ == "__main__":
    main()
