---
description: Python code formatting tools and configuration for the Qualifier project
inclusion: fileMatch
fileMatchPattern: "**/*.py"
---

# Python Code Formatting Tools

## Overview

The project uses a custom Python formatting system that combines Ruff with additional tools for dictionary alignment and comment spacing preservation.

## Tools Available

### 1. Ruff Configuration
- **Location**: `.cursor/ruff.toml`
- **Purpose**: Main Python linting and formatting
- **Features**:
  - PEP 8 compliance with project-specific rules
  - Single quotes for strings (except logging/exceptions/docstrings)
  - Dictionary value alignment (preview mode)
  - Two blank lines between top-level functions/classes
  - Import sorting and organization

### 2. Dictionary Alignment Script
- **Location**: `.cursor/scripts/align_dicts.py`
- **Purpose**: Vertical alignment of dictionary values
- **Usage**: `python3 .cursor/scripts/align_dicts.py file1.py file2.py`

**Example:**
```python
# Before
config = {
    'a': 42,
    'longer_key': 'value'
}

# After
config = {
    'a':          42,
    'longer_key': 'value'
}
```

### 3. Comment Spacing Preservation
- **Location**: `.cursor/scripts/preserve_comments.py`
- **Purpose**: Preserve custom spacing before inline comments
- **Usage**: Automatically used by the unified formatter

**Example:**
```python
# Custom alignment preserved:
var1 = 'foo'          # aligned comment
var2 = 'bar'          # stays aligned
```

### 4. Unified Formatter
- **Location**: `.cursor/scripts/format.sh`
- **Purpose**: Orchestrates all formatting tools
- **Usage**: `./.cursor/scripts/format.sh file1.py file2.py`

## Formatting Workflow

The unified formatter runs in this order:

1. **Save comment spacing** - Records custom spacing (3+ spaces) before inline comments
2. **Run dictionary alignment** - Aligns dictionary values vertically
3. **Run Ruff** - Applies standard PEP 8 formatting, import sorting, etc.
4. **Restore comment spacing** - Reapplies custom spacing that Ruff normalized

## IDE Integration

### Cursor / VS Code

The project includes pre-configured settings:

- **Keyboard Shortcut**: `Shift+Alt+F` runs the unified formatter
- **Task**: "Wayli Format (Dict + Ruff)" available in Command Palette
- **Settings**: Configured in `.vscode/settings.json`, `.vscode/tasks.json`, `.vscode/keybindings.json`

### Usage in IDE

1. Open any Python file
2. Press `Shift+Alt+F` to format
3. Or use Command Palette: `Run Task` → `Wayli Format (Dict + Ruff)`

## Command Line Usage

### Format Files
```bash
# Format specific files
./.cursor/scripts/format.sh file1.py file2.py

# Check without modifying
./.cursor/scripts/format.sh --check file1.py

# Quiet mode (only show errors)
./.cursor/scripts/format.sh --quiet file1.py
```

### Individual Tools
```bash
# Dictionary alignment only
python3 .cursor/scripts/align_dicts.py file.py

# Ruff only
ruff format file.py
ruff check file.py

# Comment preservation (used internally)
python3 .cursor/scripts/preserve_comments.py save file.py spacing.json
python3 .cursor/scripts/preserve_comments.py restore file.py spacing.json
```

## Configuration Details

### Ruff Settings (`.cursor/ruff.toml`)

Key configuration:
- **Line length**: 88 characters
- **Python version**: 3.13+
- **Quote style**: Single quotes (except docstrings)
- **Import sorting**: Automatic with known first-party modules
- **Blank lines**: Two lines between top-level definitions
- **Preview mode**: Enabled for dictionary alignment

### Project-Specific Rules

```toml
[lint.isort]
known-first-party = ["hq", "www", "samples", "ddb_models"]
known-third-party = ["boto3", "botocore", "aws_lambda_powertools", "sosw"]

[lint.per-file-ignores]
# AWS Lambda handlers can have unused arguments
"**/lambdas/**/src/app.py" = ["ARG001"]

# Tests can use magic values and assertions
"**/tests/**/*" = ["PLR2004", "S101", "ARG", "FBT", "PLR0913", "S311"]
```

## Quote Style Rules

### Single Quotes (Default)
```python
# ✅ Good - single quotes for regular strings
name = 'John'
user_data = {'name': 'Alice', 'age': 30}
user_name = user_data['name']
```

### Double Quotes (Special Cases)
```python
# ✅ Good - double quotes for logging and exceptions
logger.info("Processing user %s", username)
logger.error("Failed to connect to database: %s", error_msg)
raise ValueError("Invalid input data provided")

# ✅ Good - double quotes for docstrings
def my_function():
    """This is a proper docstring."""
    return 'result'
```

## Dictionary Alignment Rules

### Multi-line Dictionaries (Aligned)
```python
# ✅ Aligned
config = {
    'short_key'    : 'value1',
    'longer_key'   : 'value2',
    'very_long_key': 'value3',
}
```

### Single-line Dictionaries (Preserved)
```python
# ✅ Left as-is
small = {'a': 1, 'b': 2}
```

## Comment Spacing Rules

### Preserved Spacing (3+ spaces)
```python
# ✅ Custom alignment preserved
var1 = 'value1'          # aligned comment
var2 = 'value2'          # another comment
```

### Standard Spacing (2 spaces)
```python
# ✅ PEP 8 standard (not changed)
var1 = 'value1'  # standard comment
var2 = 'value2'  # another comment
```

## Troubleshooting

### Common Issues

1. **"ruff: command not found"**
   - Install ruff: `pip install ruff` or `brew install ruff`
   - The script will still run dictionary alignment and warn you

2. **Dictionary alignment doesn't work**
   - Check that dictionary is multi-line
   - Ensure keys are strings or identifiers (not computed keys)
   - Verify file has valid Python syntax

3. **IDE doesn't pick up changes**
   - Reload the IDE window
   - Check keyboard shortcut isn't conflicting
   - Try running from Command Palette first

4. **Comment spacing not preserved**
   - Only spacing of 3+ spaces is preserved
   - 2 spaces is PEP 8 standard and won't be changed
   - Comments must be inline (not on their own line)

### Verification

Test the formatter on a sample file:

```bash
# Create test file
cat > /tmp/test_format.py << 'EOF'
import json
import datetime

def test_function():
    """Test function with various formatting."""
    
    # Dictionary alignment test
    config = {
        'a': 42,
        'longer_key': 'value',
        'very_long_key_name': 'another_value'
    }
    
    # Comment spacing test
    var1 = 'foo'          # aligned comment
    var2 = 'bar'          # stays aligned
    
    # Logging test (should use double quotes)
    logger.info('This should become double quotes: %s', var1)
    
    return config
EOF

# Run formatter
./.cursor/scripts/format.sh /tmp/test_format.py

# View result
cat /tmp/test_format.py
```

Expected result:
- Dictionary values aligned
- Custom comment spacing preserved
- Logging message uses double quotes
- Two blank lines between functions
- Imports properly sorted

## Integration with Pre-commit

Add to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: qualifier-format
        name: Qualifier Format (Dict + Ruff)
        entry: .cursor/scripts/format.sh
        language: system
        types: [python]
        pass_filenames: true
```

## Performance Notes

- Dictionary alignment uses Python AST parsing (fast and reliable)
- Comment preservation uses regex matching (efficient)
- Ruff is very fast (written in Rust)
- Total formatting time: typically < 1 second per file