from rich.console import Console
from rich.text import Text


def hello_world():
    """
    This function prints a colorful hello world message,
    gets the user's name, and prints a personalized greeting.
    """
    console = Console()

    # A colorful hello world message
    hello_text = Text("Hello, World!", style="bold magenta")
    console.print(hello_text)

    # Get user's name
    name = console.input("[bold green]What's your name? [/bold green]")

    # Display personalized greeting
    greeting = Text(f"Hello, {name}!", style="bold blue")
    console.print(greeting)


if __name__ == "__main__":
    hello_world()
