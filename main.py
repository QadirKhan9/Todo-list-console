"""
Console Todo Application
Entry point for the application
"""
from cli import TodoCLI

def main():
    """Main entry point for the application"""
    cli = TodoCLI()
    cli.run()

if __name__ == "__main__":
    main()