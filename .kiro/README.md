# Kiro Configuration for Qualifier Project

This directory contains Kiro-specific configuration, steering files, and development tools for the Qualifier Lead Generation platform.

## Directory Structure

```
.kiro/
├── steering/                    # Steering files for agent guidance
│   ├── project-overview.md      # Core project overview and architecture
│   ├── development-standards.md # Development standards and coding guidelines
│   ├── infrastructure-patterns.md # AWS SAM and infrastructure patterns
│   ├── frontend-guidelines.md   # Frontend development guidelines
│   ├── readme-index.md         # Index of all README files across repositories
│   └── formatting-tools.md     # Python formatting tools and configuration
├── settings/                   # Kiro configuration files
│   └── mcp.json                # MCP server configuration for this workspace
├── scripts/                    # Python formatting scripts (copied from .cursor)
│   ├── align_dicts.py          # Dictionary value alignment
│   ├── preserve_comments.py    # Comment spacing preservation
│   ├── format.sh               # Unified formatter wrapper
│   ├── README.md               # Detailed formatting documentation
│   └── SETUP.md                # Quick setup guide
├── ruff.toml                   # Ruff configuration (copied from .cursor)
└── README.md                   # This file
```

## Steering Files

The steering files provide comprehensive guidance for AI agents working on the Qualifier project:

### Always Applied
- **project-overview.md**: Core project architecture, user flow, and technology stack
- **development-standards.md**: Python coding standards, Lambda patterns, and best practices
- **infrastructure-patterns.md**: AWS SAM templates, naming conventions, and deployment patterns
- **frontend-guidelines.md**: Frontend development patterns, CSS/JS guidelines, and performance
- **readme-index.md**: Comprehensive index of all documentation across repositories

### Conditionally Applied
- **formatting-tools.md**: Applied when working with Python files, provides formatting tool usage

## Development Tools

### Python Formatting
The project includes a comprehensive Python formatting system:

1. **Ruff**: Main linting and formatting (configured in `ruff.toml`)
2. **Dictionary Alignment**: Vertical alignment of dictionary values
3. **Comment Preservation**: Maintains custom spacing before inline comments
4. **Unified Formatter**: Orchestrates all formatting tools (`scripts/format.sh`)

### Usage
```bash
# Format Python files
./.kiro/scripts/format.sh file1.py file2.py

# Check without modifying
./.kiro/scripts/format.sh --check file1.py

# Individual tools
python3 .kiro/scripts/align_dicts.py file.py
ruff format file.py
```

## MCP Configuration

The `settings/mcp.json` file contains Model Context Protocol server configurations for this workspace, including GitHub integration for the qualifier-co repository. This workspace-level configuration will override any user-level MCP settings in `~/.kiro/settings/mcp.json`.

## Integration with Existing .cursor Setup

This .kiro configuration complements the existing .cursor setup:

- **Steering files** provide comprehensive project guidance
- **Scripts and tools** are copied from .cursor for consistency
- **Configuration files** maintain the same settings as .cursor
- **Documentation** indexes all README files across repositories

## Key Features

### Comprehensive Project Knowledge
- Complete architecture overview from all repositories
- Development standards and coding guidelines
- Infrastructure patterns and AWS best practices
- Frontend development guidelines
- Indexed documentation from all README files

### Consistent Formatting
- Python code formatting with Ruff
- Dictionary value alignment
- Comment spacing preservation
- Quote style enforcement (single quotes default, double for logging/exceptions)

### Development Workflow Support
- Lambda function patterns and templates
- AWS SAM configuration standards
- Frontend development guidelines
- Testing and deployment patterns

## Getting Started

1. **Read the steering files** to understand project architecture and standards
2. **Use formatting tools** for consistent Python code style
3. **Reference README index** for specific documentation needs
4. **Follow infrastructure patterns** for AWS resource creation

## Maintenance

When updating the project:

1. **Update steering files** when architecture or standards change
2. **Sync formatting tools** if .cursor configuration changes
3. **Update README index** when new documentation is added
4. **Review MCP configuration** for any new integrations needed

## Support

For questions about Kiro configuration:
- Check steering files for project-specific guidance
- Reference README index for documentation locations
- Review formatting tools documentation for code style questions
- Consult infrastructure patterns for AWS deployment guidance