"""Main CLI interface for Supabase ToDo app"""
import sys
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich import print as rprint

from src.auth import AuthManager
from src.todos import TodoManager


console = Console()


def print_error(message: str):
    """Print error message"""
    console.print(f"[red]Error: {message}[/red]")


def print_success(message: str):
    """Print success message"""
    console.print(f"[green]✓ {message}[/green]")


def show_welcome():
    """Display welcome message"""
    welcome_text = """
    [bold cyan]Supabase ToDo Application[/bold cyan]
    
    A simple CLI ToDo app using Supabase for authentication and data storage.
    """
    console.print(Panel(welcome_text, border_style="cyan"))


def handle_signup(auth: AuthManager):
    """Handle user signup"""
    console.print("\n[bold]Sign Up[/bold]")
    email = Prompt.ask("Email")
    password = Prompt.ask("Password", password=True)
    
    result = auth.sign_up(email, password)
    if result["success"]:
        print_success("Account created successfully!")
        print_success("You are now signed in.")
        return True
    else:
        print_error(result.get("error", "Sign up failed"))
        return False


def handle_signin(auth: AuthManager):
    """Handle user signin"""
    console.print("\n[bold]Sign In[/bold]")
    email = Prompt.ask("Email")
    password = Prompt.ask("Password", password=True)
    
    result = auth.sign_in(email, password)
    if result["success"]:
        print_success("Signed in successfully!")
        return True
    else:
        print_error(result.get("error", "Sign in failed"))
        return False


def handle_signout(auth: AuthManager):
    """Handle user signout"""
    result = auth.sign_out()
    if result["success"]:
        print_success("Signed out successfully!")
    else:
        print_error(result.get("error", "Sign out failed"))


def show_todos(todo_manager: TodoManager):
    """Display all todos in a table"""
    result = todo_manager.list_all()
    
    if not result["success"]:
        print_error(result.get("error", "Failed to fetch todos"))
        return
    
    todos = result["todos"]
    
    if not todos:
        console.print("\n[yellow]No todos found. Create one to get started![/yellow]")
        return
    
    table = Table(title="Your ToDos", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=8)
    table.add_column("Title", style="cyan")
    table.add_column("Description", style="white")
    table.add_column("Status", justify="center")
    table.add_column("Created", style="dim")
    
    for todo in todos:
        status = "[green]✓ Done[/green]" if todo["completed"] else "[yellow]○ Pending[/yellow]"
        description = todo.get("description") or "-"
        created = todo["created_at"][:10] if todo.get("created_at") else "-"
        todo_id = str(todo["id"])[:8] + "..."
        
        table.add_row(
            todo_id,
            todo["title"],
            description,
            status,
            created,
        )
    
    console.print("\n")
    console.print(table)


def handle_create_todo(todo_manager: TodoManager):
    """Handle creating a new todo"""
    console.print("\n[bold]Create New ToDo[/bold]")
    title = Prompt.ask("Title")
    description = Prompt.ask("Description (optional)", default="")
    
    if not description:
        description = None
    
    result = todo_manager.create(title, description)
    if result["success"]:
        print_success(f"ToDo '{title}' created successfully!")
    else:
        print_error(result.get("error", "Failed to create todo"))


def handle_update_todo(todo_manager: TodoManager):
    """Handle updating a todo"""
    result = todo_manager.list_all()
    if not result["success"] or not result["todos"]:
        print_error("No todos available to update")
        return
    
    show_todos(todo_manager)
    console.print("\n[bold]Update ToDo[/bold]")
    
    todo_id = Prompt.ask("Enter ToDo ID to update")
    
    # Find the todo
    todo = next((t for t in result["todos"] if str(t["id"]).startswith(todo_id)), None)
    if not todo:
        print_error("ToDo not found")
        return
    
    console.print(f"\nCurrent title: [cyan]{todo['title']}[/cyan]")
    new_title = Prompt.ask("New title (press Enter to keep current)", default=todo["title"])
    
    current_desc = todo.get("description") or ""
    console.print(f"Current description: [cyan]{current_desc}[/cyan]")
    new_description = Prompt.ask("New description (press Enter to keep current)", default=current_desc)
    
    if not new_description:
        new_description = None
    
    result = todo_manager.update(
        todo["id"],
        title=new_title if new_title != todo["title"] else None,
        description=new_description if new_description != current_desc else None,
    )
    
    if result["success"]:
        print_success("ToDo updated successfully!")
    else:
        print_error(result.get("error", "Failed to update todo"))


def handle_toggle_todo(todo_manager: TodoManager):
    """Handle toggling todo completion status"""
    result = todo_manager.list_all()
    if not result["success"] or not result["todos"]:
        print_error("No todos available")
        return
    
    show_todos(todo_manager)
    console.print("\n[bold]Toggle ToDo Status[/bold]")
    
    todo_id = Prompt.ask("Enter ToDo ID to toggle")
    
    # Find the todo
    todo = next((t for t in result["todos"] if str(t["id"]).startswith(todo_id)), None)
    if not todo:
        print_error("ToDo not found")
        return
    
    result = todo_manager.toggle_complete(todo["id"])
    if result["success"]:
        status = "completed" if result["todo"]["completed"] else "pending"
        print_success(f"ToDo marked as {status}!")
    else:
        print_error(result.get("error", "Failed to toggle todo"))


def handle_delete_todo(todo_manager: TodoManager):
    """Handle deleting a todo"""
    result = todo_manager.list_all()
    if not result["success"] or not result["todos"]:
        print_error("No todos available to delete")
        return
    
    show_todos(todo_manager)
    console.print("\n[bold]Delete ToDo[/bold]")
    
    todo_id = Prompt.ask("Enter ToDo ID to delete")
    
    # Find the todo
    todo = next((t for t in result["todos"] if str(t["id"]).startswith(todo_id)), None)
    if not todo:
        print_error("ToDo not found")
        return
    
    if Confirm.ask(f"Are you sure you want to delete '{todo['title']}'?"):
        result = todo_manager.delete(todo["id"])
        if result["success"]:
            print_success("ToDo deleted successfully!")
        else:
            print_error(result.get("error", "Failed to delete todo"))


def show_main_menu(auth: AuthManager, todo_manager: TodoManager):
    """Display and handle main menu"""
    while True:
        user = auth.get_current_user()
        
        if not user:
            console.print("\n[bold]Main Menu[/bold]")
            console.print("1. Sign Up")
            console.print("2. Sign In")
            console.print("3. Exit")
            
            choice = Prompt.ask("\nChoose an option", choices=["1", "2", "3"], default="3")
            
            if choice == "1":
                if handle_signup(auth):
                    continue
            elif choice == "2":
                if handle_signin(auth):
                    continue
            elif choice == "3":
                console.print("\n[cyan]Goodbye![/cyan]")
                sys.exit(0)
        else:
            console.print(f"\n[bold]Welcome, {user['email']}![/bold]")
            console.print("\n[bold]Main Menu[/bold]")
            console.print("1. List Todos")
            console.print("2. Create Todo")
            console.print("3. Update Todo")
            console.print("4. Toggle Todo Status")
            console.print("5. Delete Todo")
            console.print("6. Sign Out")
            console.print("7. Exit")
            
            choice = Prompt.ask("\nChoose an option", choices=["1", "2", "3", "4", "5", "6", "7"], default="1")
            
            if choice == "1":
                show_todos(todo_manager)
            elif choice == "2":
                handle_create_todo(todo_manager)
            elif choice == "3":
                handle_update_todo(todo_manager)
            elif choice == "4":
                handle_toggle_todo(todo_manager)
            elif choice == "5":
                handle_delete_todo(todo_manager)
            elif choice == "6":
                handle_signout(auth)
            elif choice == "7":
                console.print("\n[cyan]Goodbye![/cyan]")
                sys.exit(0)


def main():
    """Main entry point"""
    try:
        show_welcome()
        auth = AuthManager()
        todo_manager = TodoManager()
        show_main_menu(auth, todo_manager)
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrupted by user[/yellow]")
        sys.exit(0)
    except Exception as e:
        print_error(f"An unexpected error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

