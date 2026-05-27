#!/usr/bin/env python3
"""Simple and elegant task manager for the command line."""

import json
import sys
from pathlib import Path
from datetime import datetime
import argparse
from typing import Optional, List, Dict, Any
import os


class TaskManager:
    """Manage tasks stored in a JSON file."""

    def __init__(self, filepath: str = None):
        if filepath is None:
            # Use ~/.task-manager/tasks.json by default
            home = Path.home()
            data_dir = home / '.task-manager'
            data_dir.mkdir(exist_ok=True)
            filepath = str(data_dir / 'tasks.json')

        self.filepath = Path(filepath)
        self.tasks = self._load_tasks()

    def _load_tasks(self) -> List[Dict[str, Any]]:
        """Load tasks from JSON file."""
        if not self.filepath.exists():
            return []

        try:
            return json.loads(self.filepath.read_text())
        except json.JSONDecodeError:
            print("Warning: tasks.json is corrupted, starting fresh", file=sys.stderr)
            return []

    def _save_tasks(self) -> None:
        """Save tasks to JSON file."""
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        self.filepath.write_text(json.dumps(self.tasks, indent=2, ensure_ascii=False))

    def add(self, title: str, priority: str = 'medium') -> None:
        """Add a new task."""
        if not title.strip():
            print("Error: Task title cannot be empty", file=sys.stderr)
            sys.exit(1)

        if priority not in ['low', 'medium', 'high']:
            print("Error: Priority must be low, medium, or high", file=sys.stderr)
            sys.exit(1)

        task = {
            'id': len(self.tasks) + 1,
            'title': title,
            'priority': priority,
            'completed': False,
            'created': datetime.now().isoformat(),
            'due': None,
        }

        self.tasks.append(task)
        self._save_tasks()
        print(f"✓ Task added: {title}")

    def list_tasks(self, filter_by: str = None, sort_by: str = 'priority') -> None:
        """Display all tasks."""
        if not self.tasks:
            print("No tasks yet! Add one with: task-manager add 'Task title'")
            return

        tasks = self.tasks
        if filter_by == 'done':
            tasks = [t for t in tasks if t['completed']]
        elif filter_by == 'pending':
            tasks = [t for t in tasks if not t['completed']]

        if sort_by == 'priority':
            priority_order = {'high': 0, 'medium': 1, 'low': 2}
            tasks = sorted(tasks, key=lambda t: (t['completed'], priority_order.get(t['priority'], 3)))

        self._print_tasks(tasks, filter_by)

    def _print_tasks(self, tasks: List[Dict], filter_by: str = None) -> None:
        """Pretty print tasks."""
        if not tasks:
            if filter_by == 'done':
                print("No completed tasks!")
            elif filter_by == 'pending':
                print("No pending tasks!")
            return

        # Group by priority if not filtered
        if filter_by is None:
            print("\n📋 Tasks:\n")

        for task in tasks:
            status = '✓' if task['completed'] else '○'
            priority_emoji = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}
            emoji = priority_emoji.get(task['priority'], '○')

            # Strike through completed tasks
            title = task['title']
            if task['completed']:
                title = f"~~{title}~~"

            due = f" | Due: {task['due']}" if task['due'] else ""

            print(f"  {status} [{task['id']}] {emoji} {title}{due}")

        print()

    def complete(self, task_id: int) -> None:
        """Mark a task as completed."""
        task = self._find_task(task_id)
        task['completed'] = True
        self._save_tasks()
        print(f"✓ Completed: {task['title']}")

    def delete(self, task_id: int) -> None:
        """Delete a task."""
        task = self._find_task(task_id)
        self.tasks = [t for t in self.tasks if t['id'] != task_id]
        self._save_tasks()
        print(f"✓ Deleted: {task['title']}")

    def update(self, task_id: int, title: str = None, priority: str = None,
               due: str = None) -> None:
        """Update a task."""
        task = self._find_task(task_id)

        if title:
            task['title'] = title
        if priority and priority in ['low', 'medium', 'high']:
            task['priority'] = priority
        if due:
            task['due'] = due

        self._save_tasks()
        print(f"✓ Updated: {task['title']}")

    def _find_task(self, task_id: int) -> Dict[str, Any]:
        """Find a task by ID."""
        for task in self.tasks:
            if task['id'] == task_id:
                return task

        print(f"Error: Task #{task_id} not found", file=sys.stderr)
        sys.exit(1)

    def clear_completed(self) -> None:
        """Remove all completed tasks."""
        completed_count = sum(1 for t in self.tasks if t['completed'])
        self.tasks = [t for t in self.tasks if not t['completed']]
        self._save_tasks()
        print(f"✓ Cleared {completed_count} completed task(s)")


def main():
    parser = argparse.ArgumentParser(
        description='Simple task manager for the terminal',
        epilog='Examples:\n'
               '  task-manager add "Build resume"\n'
               '  task-manager list\n'
               '  task-manager done 1\n'
               '  task-manager delete 1',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Add command
    add_cmd = subparsers.add_parser('add', help='Add a new task')
    add_cmd.add_argument('title', help='Task title')
    add_cmd.add_argument('-p', '--priority', choices=['low', 'medium', 'high'],
                         default='medium', help='Task priority')
    add_cmd.add_argument('--due', help='Due date (e.g., 2026-06-15)')

    # List command
    list_cmd = subparsers.add_parser('list', help='List all tasks')
    list_cmd.add_argument('-f', '--filter', choices=['done', 'pending'],
                          help='Filter by status')
    list_cmd.add_argument('--sort', choices=['priority', 'created'],
                          default='priority', help='Sort by field')

    # Done/Complete command
    done_cmd = subparsers.add_parser('done', help='Mark task as completed')
    done_cmd.add_argument('id', type=int, help='Task ID')

    # Delete command
    delete_cmd = subparsers.add_parser('delete', help='Delete a task')
    delete_cmd.add_argument('id', type=int, help='Task ID')

    # Update command
    update_cmd = subparsers.add_parser('update', help='Update a task')
    update_cmd.add_argument('id', type=int, help='Task ID')
    update_cmd.add_argument('--title', help='New task title')
    update_cmd.add_argument('-p', '--priority', choices=['low', 'medium', 'high'],
                            help='New priority')
    update_cmd.add_argument('--due', help='Due date')

    # Clear completed command
    subparsers.add_parser('clear', help='Clear completed tasks')

    args = parser.parse_args()

    tm = TaskManager()

    if args.command == 'add':
        tm.add(args.title, args.priority)
    elif args.command == 'list':
        tm.list_tasks(filter_by=args.filter, sort_by=args.sort)
    elif args.command == 'done':
        tm.complete(args.id)
    elif args.command == 'delete':
        tm.delete(args.id)
    elif args.command == 'update':
        tm.update(args.id, args.title, args.priority, args.due)
    elif args.command == 'clear':
        tm.clear_completed()
    else:
        tm.list_tasks()


if __name__ == '__main__':
    main()
