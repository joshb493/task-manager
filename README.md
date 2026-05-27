# Task Manager CLI

A simple, elegant command-line task manager that keeps you productive. Zero configuration required.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

## Features

✨ **Dead simple** - No config, no database setup  
📝 **Quick add** - Add tasks in seconds  
🎯 **Priority levels** - Organize by high/medium/low  
✅ **Mark complete** - Track your progress  
🔍 **Filter & sort** - Find tasks by status  
💾 **Auto-save** - Tasks stored in ~/.task-manager/  
📦 **Zero dependencies** - Pure Python stdlib  

## Installation

```bash
git clone https://github.com/joshb493/task-manager.git
cd task-manager
chmod +x task_manager.py

# Optional: add to PATH for easy access
sudo cp task_manager.py /usr/local/bin/task-manager
```

## Quick Start

### Add a task
```bash
task-manager add "Build GitHub portfolio"
task-manager add "Learn Python" -p high
```

### List tasks
```bash
task-manager list
```

### Mark as done
```bash
task-manager done 1
```

### Delete a task
```bash
task-manager delete 2
```

## Usage

### Commands

```bash
# Add a new task
task-manager add "Task description" [-p PRIORITY] [--due DATE]

# List all tasks (default)
task-manager list [--filter done|pending] [--sort priority|created]

# Mark a task as completed
task-manager done <TASK_ID>

# Delete a task
task-manager delete <TASK_ID>

# Update a task
task-manager update <TASK_ID> [--title "New title"] [-p PRIORITY] [--due DATE]

# Clear all completed tasks
task-manager clear
```

### Examples

**Add tasks with different priorities:**
```bash
task-manager add "Fix critical bug" -p high
task-manager add "Refactor code" -p medium
task-manager add "Update documentation" -p low
```

**List and filter:**
```bash
# Show all tasks
task-manager list

# Show only pending tasks
task-manager list --filter pending

# Show only completed tasks
task-manager list --filter done
```

**Mark tasks as done:**
```bash
task-manager done 1
task-manager done 3
task-manager done 5
```

**Update a task:**
```bash
task-manager update 2 --title "New task name" -p high
```

**Clean up:**
```bash
task-manager clear  # Remove all completed tasks
```

## Task Display

Tasks show with visual indicators:

```
📋 Tasks:

  ○ [1] 🔴 Fix critical bug
  ○ [2] 🟡 Refactor code
  ✓ [3] 🟢 Update documentation
```

- `○` = pending, `✓` = completed
- 🔴 = high priority
- 🟡 = medium priority
- 🟢 = low priority

## Storage

Tasks are stored in `~/.task-manager/tasks.json`:

```json
[
  {
    "id": 1,
    "title": "Build GitHub portfolio",
    "priority": "high",
    "completed": false,
    "created": "2026-06-01T15:30:45.123456",
    "due": null
  }
]
```

You can manually edit this file if needed. It's a simple JSON format.

## Tips

**Alias for faster typing:**
```bash
alias tm="task-manager"
tm add "Quick task"
tm list
```

**Redirect to file:**
```bash
task-manager list > my_tasks.txt
```

**Combine with other tools:**
```bash
# Count pending tasks
task-manager list --filter pending | wc -l

# Show pending in your shell prompt
task-manager list --filter pending 2>/dev/null | grep "○" | wc -l
```

## Performance

- ⚡ Instant startup
- 💾 Minimal memory usage
- 📂 Works offline
- 🔄 Auto-syncs to JSON

Designed to be lightweight and fast, even with hundreds of tasks.

## License

MIT License - see LICENSE file for details

## Contributing

Issues and pull requests welcome!

---

**Get things done. Keep it simple.** ✨
