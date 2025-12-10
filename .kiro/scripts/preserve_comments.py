#!/usr/bin/env python3
"""
Preserve custom spacing before inline comments.

This script saves and restores spacing before inline comments that exceeds
the PEP 8 standard of 2 spaces, preventing formatters from normalizing them.
"""

import argparse
import json
from pathlib import Path
import re
import sys


def save_comment_spacing(file_path: Path, output_file: Path) -> None:
    """
    Save spacing before inline comments to a JSON file.

    Args:
        file_path: Python file to analyze
        output_file: JSON file to save spacing data
    """
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f'Error reading {file_path}: {e}', file=sys.stderr)
        sys.exit(1)

    lines = content.split('\n')
    comment_spacing = {}

    # Pattern: capture spaces before # (must have at least 3 spaces to preserve)
    pattern = re.compile(r'^(.+?)(\s{3,})(#.*)$')

    for i, line in enumerate(lines):
        match = pattern.match(line)
        if match:
            code_part, spaces, comment_part = match.groups()
            # Store the number of spaces if more than 2 (PEP 8 standard)
            if len(spaces) > 2:
                # Also store the code and comment to validate later
                comment_spacing[str(i)] = {
                    'spaces': len(spaces),
                    'code': code_part.rstrip(),
                    'comment': comment_part,
                }

    # Save to JSON
    try:
        output_file.write_text(json.dumps(comment_spacing, indent=2), encoding='utf-8')
    except Exception as e:
        print(f'Error writing {output_file}: {e}', file=sys.stderr)
        sys.exit(1)


def restore_comment_spacing(file_path: Path, spacing_file: Path) -> None:
    """
    Restore custom spacing before inline comments from a JSON file.

    Args:
        file_path: Python file to modify
        spacing_file: JSON file with spacing data
    """
    # Load spacing data
    try:
        spacing_data = json.loads(spacing_file.read_text(encoding='utf-8'))
    except Exception as e:
        print(f'Error reading {spacing_file}: {e}', file=sys.stderr)
        sys.exit(1)

    if not spacing_data:
        return

    # Load file content
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f'Error reading {file_path}: {e}', file=sys.stderr)
        sys.exit(1)

    lines = content.split('\n')
    modified = False

    # Pattern to match any inline comment with 2+ spaces
    pattern = re.compile(r'^(.+?)(\s{2,})(#.*)$')

    for line_num_str, data in spacing_data.items():
        line_num = int(line_num_str)

        if line_num >= len(lines):
            continue

        line = lines[line_num]
        match = pattern.match(line)

        if match:
            code_part, current_spaces, comment_part = match.groups()

            # Validate that code and comment haven't changed significantly
            if (
                code_part.rstrip() == data['code']
                and comment_part == data['comment']
            ):
                # Restore original spacing
                desired_spacing = data['spaces']
                lines[line_num] = f'{code_part.rstrip()}{" " * desired_spacing}{comment_part}'
                modified = True

    if modified:
        # Write back
        try:
            file_path.write_text('\n'.join(lines), encoding='utf-8')
        except Exception as e:
            print(f'Error writing {file_path}: {e}', file=sys.stderr)
            sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Preserve custom spacing before inline comments'
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Save command
    save_parser = subparsers.add_parser('save', help='Save comment spacing')
    save_parser.add_argument('file', type=Path, help='Python file to analyze')
    save_parser.add_argument('output', type=Path, help='JSON file to save data')

    # Restore command
    restore_parser = subparsers.add_parser('restore', help='Restore comment spacing')
    restore_parser.add_argument('file', type=Path, help='Python file to modify')
    restore_parser.add_argument('input', type=Path, help='JSON file with spacing data')

    args = parser.parse_args()

    if args.command == 'save':
        save_comment_spacing(args.file, args.output)
    elif args.command == 'restore':
        restore_comment_spacing(args.file, args.input)


if __name__ == '__main__':
    main()

