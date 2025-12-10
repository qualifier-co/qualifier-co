# Wayli Formatting Scripts

This directory (`.cursor/scripts/`) contains custom formatting scripts for the Wayli project.

## Custom Python Formatters

### Dictionary Alignment

The `align_dicts.py` script provides automatic vertical alignment of dictionary values in Python code, which is not supported by Ruff's built-in formatter.

**Example:**

```python
# Before
{
    'a': 42,
    'foo': 'bar',
    'longer_key': 'value'
}

# After
{
    'a':          42,
    'foo':        'bar',
    'longer_key': 'value'
}
```

### Comment Spacing Preservation

The `preserve_comments.py` script saves and restores custom spacing before inline comments, preventing Ruff from normalizing them to PEP 8's 2-space standard.

**Example:**

```python
# Your custom alignment is preserved:
var1 = 'foo'          # aligned comment
var2 = 'bar'          # stays aligned

# After Ruff would normally make it:
var1 = 'foo'  # comment
var2 = 'bar'  # comment

# But with our wrapper, it stays aligned!
```

### Usage

#### Direct Usage

```bash
# Format files
python3 .cursor/scripts/align_dicts.py file1.py file2.py

# Check without modifying
python3 .cursor/scripts/align_dicts.py --check file1.py file2.py

# Quiet mode (only show errors)
python3 .cursor/scripts/align_dicts.py --quiet file1.py
```

#### Unified Formatter

The `format.sh` script combines dictionary alignment with Ruff formatting:

```bash
# Format files (dict alignment + ruff)
./.cursor/scripts/format.sh file1.py file2.py

# Check mode
./.cursor/scripts/format.sh --check file1.py file2.py
```

## IDE Integration

### Cursor / VS Code

#### Option 1: Configure as Default Python Formatter

Add to `.vscode/settings.json` (or Cursor's settings):

```json
{
  "python.formatting.provider": "none",
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.fixAll": "explicit",
      "source.organizeImports": "explicit"
    }
  }
}
```

Then add a task in `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Format with Dict Alignment",
      "type": "shell",
      "command": "${workspaceFolder}/scripts/format.sh",
      "args": ["${file}"],
      "presentation": {
        "reveal": "silent",
        "panel": "shared"
      },
      "problemMatcher": []
    }
  ]
}
```

Bind a keyboard shortcut in `keybindings.json`:

```json
[
  {
    "key": "shift+alt+f",
    "command": "workbench.action.tasks.runTask",
    "args": "Format with Dict Alignment",
    "when": "editorTextFocus && editorLangId == python"
  }
]
```

#### Option 2: Create a Custom Command

Create `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "wayli-format",
      "type": "shell",
      "command": "${workspaceFolder}/scripts/format.sh",
      "args": ["${file}"],
      "problemMatcher": []
    }
  ]
}
```

### PyCharm / IntelliJ

1. Go to **Settings** → **Tools** → **External Tools**
2. Click **+** to add a new tool
3. Configure:
   - **Name**: Wayli Format
   - **Program**: `$ProjectFileDir$/scripts/format.sh`
   - **Arguments**: `$FilePath$`
   - **Working Directory**: `$ProjectFileDir$`
4. Go to **Settings** → **Keymap**
5. Search for "Wayli Format" and assign a keyboard shortcut

### Pre-commit Hook

Add to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: wayli-format
        name: Wayli Dictionary Alignment + Ruff Format
        entry: .cursor/scripts/format.sh
        language: system
        types: [python]
        pass_filenames: true
```

## How It Works

The `format.sh` wrapper orchestrates multiple formatting steps:

1. **Save Comment Spacing**
   - Scans file for inline comments with 3+ spaces before `#`
   - Saves spacing data to temporary JSON file

2. **Dictionary Alignment**
   - Finds multi-line dictionaries using Python AST
   - Aligns values by calculating max key length
   - Preserves single-line dicts

3. **Ruff Format**
   - Applies standard formatting rules from `ruff.toml`
   - Normalizes code style per PEP 8

4. **Restore Comment Spacing**
   - Reapplies custom spacing before inline comments
   - Validates code/comment match before restoring
   - Cleans up temporary files

## Limitations

### Dictionary Alignment
- Only processes multi-line dictionaries (single-line dicts are left unchanged)
- Works with string and identifier keys (not computed keys)
- Alignment is per-dictionary (nested dicts are aligned independently)
- May not work with extremely complex dictionary structures

### Comment Spacing Preservation
- Only preserves spacing of 3+ spaces (2 spaces is PEP 8 standard)
- Validates code and comment match before restoring
- Won't restore if line changed significantly during formatting

## Testing

Test the formatter on sample files:

```bash
# Create a test file
cat > /tmp/test_dict.py << 'EOF'
my_dict = {
    'a': 42,
    'foo': 'bar',
    'longer_key': 'value'
}
EOF

# Run formatter
./scripts/format.sh /tmp/test_dict.py

# View result
cat /tmp/test_dict.py
```

