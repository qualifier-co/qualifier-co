# Quick Setup Guide: Dictionary Alignment Formatter

## What Was Created

A custom Python formatter that:
1. **Aligns dictionary values vertically** (not supported by Ruff)
2. **Preserves custom spacing before inline comments** (Ruff enforces PEP 8's 2-space standard)

### Files Created

```
.cursor/
├── ruff/
│   └── ruff.toml               # Ruff configuration
└── scripts/
    ├── align_dicts.py          # Dictionary alignment script
    ├── preserve_comments.py    # Comment spacing preservation
    ├── format.sh               # Wrapper orchestrating all formatters
    ├── README.md               # Detailed documentation
    └── SETUP.md                # This file

.vscode/
├── settings.json       # VS Code/Cursor settings
├── tasks.json          # Format tasks
└── keybindings.json    # Keyboard shortcuts
```

## Quick Start

### 1. Install Ruff (if not already installed)

Choose one method:

```bash
# Via pip
pip install ruff

# Via homebrew (macOS)
brew install ruff

# Via uvx (recommended)
curl -LsSf https://astral.sh/ruff/install.sh | sh
```

### 2. Configure Your IDE

#### For Cursor / VS Code

The configuration files are already created. Just:

1. **Reload your IDE** to pick up the new settings
2. **Test the formatter**: Press `Shift+Alt+F` on any Python file
3. Or use Command Palette: `Run Task` → `Wayli Format (Dict + Ruff)`

#### For PyCharm

1. Go to **Settings** → **Tools** → **External Tools**
2. Click **+** to add:
   - **Name**: Wayli Format
   - **Program**: `$ProjectFileDir$/.cursor/scripts/format.sh`
   - **Arguments**: `$FilePath$`
   - **Working Directory**: `$ProjectFileDir$`
3. Assign a keyboard shortcut in **Settings** → **Keymap**

### 3. Test It

Create a test file:

```python
# Dictionary alignment test
test_dict = {
    'a': 42,
    'longer_key': 'value'
}

# Comment spacing test
var1 = 'foo'          # aligned comment
var2 = 'bar'          # stays aligned
```

Run format (`Shift+Alt+F` in Cursor/VS Code), and it should become:

```python
# Dictionary alignment test
test_dict = {
    'a':           42,
    'longer_key':  'value'
}

# Comment spacing test (spacing preserved!)
var1 = 'foo'          # aligned comment
var2 = 'bar'          # stays aligned
```

## Usage

### In Your IDE

- **Format on demand**: `Shift+Alt+F` (or your configured shortcut)
- **Format on save**: Enable in settings (currently disabled by default)

### From Command Line

```bash
# Format files
./.cursor/scripts/format.sh file1.py file2.py

# Check without modifying  
./.cursor/scripts/format.sh --check file1.py

# Dict alignment only
python3 .cursor/scripts/align_dicts.py file1.py
```

## How It Works

1. **Dictionary Alignment** runs first
   - Finds multi-line dictionaries using Python AST
   - Aligns values by calculating max key length
   - Preserves single-line dicts

2. **Ruff Format** runs second
   - Applies standard formatting rules from `ruff.toml`
   - Won't undo the dictionary alignment

## Troubleshooting

### "ruff: command not found"

The script will still run dictionary alignment and warn you. To fix:
- Install ruff using one of the methods above
- Or configure your IDE to use the Ruff extension

### Alignment doesn't work

Check that:
- Dictionary is multi-line (single-line dicts are preserved)
- Keys are strings or identifiers (not computed keys)
- File has valid Python syntax

### IDE doesn't pick up changes

- Reload the IDE window
- Check that keyboard shortcut isn't conflicting
- Try running from Command Palette first

## Advanced Configuration

### Enable Format on Save

Edit `.vscode/settings.json`:

```json
{
  "[python]": {
    "editor.formatOnSave": true
  }
}
```

### Change Keyboard Shortcut

Edit `.vscode/keybindings.json` and change:

```json
{
  "key": "shift+alt+f",  // Change this
  "command": "workbench.action.tasks.runTask",
  "args": "Wayli Format (Dict + Ruff)"
}
```

### Add to Pre-commit Hook

Create/update `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: wayli-format
        name: Wayli Format (Dict + Ruff)
        entry: .cursor/scripts/format.sh
        language: system
        types: [python]
```

## Need Help?

See `.cursor/scripts/README.md` for detailed documentation.

