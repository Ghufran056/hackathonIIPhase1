"""
Main CLI entry point for the Todo Console Application
"""

import argparse
import sys
from src.services.todo_service import TodoService
from src.cli.commands import (
    add_command,
    list_command,
    update_command,
    delete_command,
    complete_command,
    incomplete_command
)
from src.cli.menu import run_interactive_mode


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser for the CLI.

    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog='todo',
        description='Todo Console Application',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add --title "Buy groceries" --description "Milk, bread, eggs"
  todo list
  todo update 1 --title "Updated title" --description "Updated description"
  todo delete 1
  todo complete 1
  todo incomplete 1
  todo --interactive    (Run in interactive menu mode)
        """
    )

    # Add global argument for interactive mode
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Run in interactive menu mode')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', aliases=['a'], help='Add a new task')
    add_parser.add_argument('-t', '--title', required=True, help='Task title')
    add_parser.add_argument('-d', '--desc', '--description', dest='description',
                           default='', help='Task description')

    # List command
    list_parser = subparsers.add_parser('list', aliases=['ls'], help='List all tasks')

    # Update command
    update_parser = subparsers.add_parser('update', aliases=['u'], help='Update an existing task')
    update_parser.add_argument('task_id', type=int, help='ID of the task to update')
    update_parser.add_argument('-t', '--title', help='New task title')
    update_parser.add_argument('-d', '--desc', '--description', dest='description',
                              help='New task description')

    # Delete command
    delete_parser = subparsers.add_parser('delete', aliases=['del'], help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='ID of the task to delete')

    # Complete command
    complete_parser = subparsers.add_parser('complete', aliases=['done'], help='Mark task as complete')
    complete_parser.add_argument('task_id', type=int, help='ID of the task to mark as complete')

    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', aliases=['undo'], help='Mark task as incomplete')
    incomplete_parser.add_argument('task_id', type=int, help='ID of the task to mark as incomplete')

    return parser


def main():
    """
    Main entry point for the application.
    """
    parser = create_parser()
    args = parser.parse_args()

    # Check if interactive mode is requested
    if args.interactive:
        try:
            run_interactive_mode()
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user. Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            sys.exit(1)
        return

    # If no command is provided, show help
    if args.command is None:
        # If no arguments provided at all, default to interactive mode
        if len(sys.argv) == 1:
            try:
                run_interactive_mode()
            except KeyboardInterrupt:
                print("\n\nOperation cancelled by user. Goodbye!")
                sys.exit(0)
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                sys.exit(1)
        else:
            parser.print_help()
            sys.exit(1)
        return

    # Create the service instance
    service = TodoService()

    # Dispatch to the appropriate command handler
    try:
        if args.command in ['add', 'a']:
            add_command(vars(args), service)
        elif args.command in ['list', 'ls']:
            list_command(vars(args), service)
        elif args.command in ['update', 'u']:
            update_command(vars(args), service)
        elif args.command in ['delete', 'del']:
            delete_command(vars(args), service)
        elif args.command in ['complete', 'done']:
            complete_command(vars(args), service)
        elif args.command in ['incomplete', 'undo']:
            incomplete_command(vars(args), service)
        else:
            parser.print_help()
            sys.exit(1)
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()