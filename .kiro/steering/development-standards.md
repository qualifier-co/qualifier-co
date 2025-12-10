---
description: Development standards and coding guidelines for the Qualifier project
inclusion: always
---

# Development Standards

## AWS Lambda Development

### Default Choice
- **Always** create AWS Lambda functions for new features
- **Runtime**: Python 3.13 required for all Lambda functions
- **Infrastructure**: Use AWS SAM templates, referencing existing function patterns
- **Base Class**: Always use `sosw.app.Processor` class from `sosw` package as the base class for all functions
- **Components**: Use functionality of the `sosw` framework as the middleware to simplify access to different AWS services
- **DynamoDB**: Always use `self.get_ddbc('TABLE_SLUG')` as the middleware to access DynamoDB. Import raw mappings of tables from `ddb_models` AWS Lambda Layer

### Required Lambda Structure

Every new Lambda function must include:

```
LAMBDA_NAME/
├── src/
│   └── app.py              # Main application code
├── test/
│   └── test_main.py        # Initial test file for processor initialization
├── template.yaml           # AWS SAM template
├── samconfig.toml          # SAM configuration for prod and staging
└── requirements.txt        # Python dependencies
```

## Python Coding Standards

### Code Style Guidelines

Follow **PEP-8** with these specific exceptions:
- Use **two blank lines** between classes and functions
- Align dictionary values vertically for readability

### Quote Style Rules

#### Single Quotes for Regular Code
Use single quotes for all regular strings, dictionary keys, and values:

```python
# ✅ Good - single quotes
name = 'John'
user_data = {'name': 'Alice', 'age': 30}
user_name = user_data['name']

# ❌ Bad - double quotes for regular strings
name = "John"
user_data = {"name": "Alice", "age": 30}
user_name = user_data["name"]
```

#### Double Quotes for Logging and Exceptions
Use double quotes specifically for logging messages and exception messages:

```python
# ✅ Good - double quotes for logging and exceptions
logger.info("Processing user %s", username)
logger.error("Failed to connect to database: %s", error_msg)
raise ValueError("Invalid input data provided")

# ❌ Bad - single quotes for logging and exceptions
logger.info('Processing user %s', username)
raise ValueError('Invalid input data provided')
```

#### Docstrings Always Use Double Quotes
```python
# ✅ Good
def my_function():
    """This is a proper docstring."""
    return 'result'

# ❌ Bad
def my_function():
    '''This should use double quotes.'''
    return 'result'
```

### Dictionary Value Alignment
Dictionaries should have their values aligned for better readability:

```python
# ✅ Good - values aligned with single quotes
config = {
    'short_key'    : 'value1',
    'longer_key'   : 'value2', 
    'very_long_key': 'value3',
}

# ❌ Bad - values not aligned and wrong quotes
config = {
    "short_key": "value1",
    "longer_key": "value2", 
    "very_long_key": "value3",
}
```

### Logging Requirements

```python
# ❌ NEVER use f-strings in logging
logger.info(f"Processing user {user_id}")

# ✅ ALWAYS use % formatting
logger.info("Processing user %s", user_id)
```

### Import Organization

Structure imports in this exact order:

```python
# 1. Full imports - core/popular packages
import datetime
import json

# 2. Full imports - custom packages  
import my_module

# 3. Partial imports - core packages
from datetime import timedelta
from typing import Dict, List

# 4. Partial imports - custom packages
from ddb_models.foo import FooModel
```

### Architecture Patterns

- **Base Class**: Always inherit from `sosw.app.Processor` class
- **Components**: Utilize `sosw.components` where applicable
- **Statistics**: Include `self.stats` tracking (automatically collected by sosw.app.Processor)
- **Performance**: Use `@benchmark` decorator from `sosw.components.benchmark` for external service calls

### Error Handling

- **❌ FORBIDDEN**: `try: except: pass` patterns
- **❌ NEVER** wrap `__call__` method with silent exception handling
- **✅ REQUIRED**: Lambda functions must raise exceptions when errors occur
- **Principle**: Fail fast and loud - don't silently log and continue

## File Naming Conventions

Use underscores for file and folder names:
- `save_event/` NOT `save-event/`
- `wizard_steps` NOT `wizard-steps`

## Best Practices

- Minimize unnecessary classes and enums unless strongly justified
- Study existing `sosw` package code patterns before implementation
- Maintain consistency with existing function structures
- Use **two blank lines** between top-level functions and classes
- Follow the principle of least privilege for IAM policies

## Code Formatting

The project uses Ruff for Python code formatting and linting. Key configuration:

- **Line length**: 88 characters (same as Black)
- **Python version**: 3.13+
- **Dictionary alignment**: Enabled via preview mode
- **Blank line enforcement**: Two lines between top-level definitions
- **Import sorting**: Automatic import organization

### Formatting Commands

```bash
# Check for linting issues
ruff check .

# Fix auto-fixable issues
ruff check --fix .

# Format all Python files
ruff format .

# Check formatting without making changes
ruff format --check .
```

## Environment Variables

All Lambda functions should expect the environment variables only if required for their work, for example:

| Variable | Description |
|----------|-------------|
| `STAGE` | Deployment stage (dev/staging/prod) |
| `EVENTS_TABLE` | DynamoDB events table name |
| `WIZARD_STEPS_TABLE` | DynamoDB wizard_steps table name |
| `CONVERSIONS_TABLE` | DynamoDB conversions table name |
| `UPLOADS_BUCKET` | S3 bucket for file uploads |
| `SALESFORCE_SECRET_NAME` | Secrets Manager secret name for Salesforce |
| `BOBERDOO_SECRET_NAME` | Secrets Manager secret name for Boberdoo |