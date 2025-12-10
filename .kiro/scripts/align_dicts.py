#!/usr/bin/env python3
"""
Dictionary value alignment formatter for Python code.

This script aligns dictionary values vertically by adding appropriate spacing
after keys to ensure all colons align at the same column within each dictionary.

It also preserves custom spacing before inline comments, preventing formatters
from normalizing them to the standard 2 spaces.
"""

import argparse
import ast
from pathlib import Path
import re
import sys


def find_dict_literals(content: str) -> list[tuple[int, int, str]]:
    """
    Find dictionary literals in Python code and return their locations.

    Returns list of tuples: (start_line, end_line, dict_content)
    """
    try:
        tree = ast.parse(content)
    except SyntaxError:
        # If code has syntax errors, return empty list
        return []

    dicts = []
    lines = content.split('\n')

    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            start_line = node.lineno - 1  # Convert to 0-based
            end_line = node.end_lineno - 1 if node.end_lineno else start_line

            # Only process multi-line dicts
            if end_line > start_line:
                dict_content = '\n'.join(lines[start_line : end_line + 1])
                dicts.append((start_line, end_line, dict_content))

    return dicts


def align_dict(dict_str: str) -> str:
    """
    Align values in a dictionary string.

    Example:
        {'a': 42, 'foo': 'bar'} → {'a':    42, 'foo': 'bar'}
    """
    lines = dict_str.split('\n')

    # Pattern to match key-value pairs (handles strings, numbers, identifiers)
    # Captures: (indent)(key)(colon and spaces)(rest of line)
    pattern = re.compile(r'^(\s*)(["\'][\w\-]+["\']|\w+)(\s*:\s*)(.+)$')

    key_value_lines = []
    max_key_length = 0

    for i, line in enumerate(lines):
        match = pattern.match(line)
        if match:
            indent, key, colon_space, rest = match.groups()
            key_length = len(key)
            max_key_length = max(max_key_length, key_length)
            # Strip leading/trailing spaces from the value part
            value = rest.rstrip()
            key_value_lines.append((i, indent, key, value))

    # If no key-value pairs found or only one, return original
    if len(key_value_lines) < 2:
        return dict_str

    # Reconstruct with aligned values
    result_lines = lines[:]
    for line_idx, indent, key, value in key_value_lines:
        # Calculate spacing needed: max_key_length - current key length + 1 space
        padding = max_key_length - len(key) + 1
        aligned_line = '{}{}: {}{}'.format(indent, key, ' ' * padding, value)
        result_lines[line_idx] = aligned_line

    return '\n'.join(result_lines)


def preserve_comment_spacing(content: str) -> dict[int, int]:
    """
    Extract spacing before inline comments to preserve them.

    Returns dict mapping line numbers to number of spaces before comment.
    """
    lines = content.split('\n')
    comment_spacing = {}

    # Pattern: capture spaces before # (must have at least 3 spaces to preserve)
    pattern = re.compile(r'^(.*)(\s{3,})(#.*)$')

    for i, line in enumerate(lines):
        match = pattern.match(line)
        if match:
            code_part, spaces, comment_part = match.groups()
            # Store the number of spaces if more than 2 (PEP 8 standard)
            if len(spaces) > 2:
                comment_spacing[i] = len(spaces)

    return comment_spacing


def restore_comment_spacing(content: str, spacing_map: dict[int, int]) -> str:
    """
    Restore custom spacing before inline comments.

    Args:
        content: The formatted content
        spacing_map: Map of line numbers to desired spacing

    Returns:
        Content with restored comment spacing
    """
    if not spacing_map:
        return content

    lines = content.split('\n')

    # Pattern to match any inline comment with 2+ spaces
    pattern = re.compile(r'^(.+?)(\s{2,})(#.*)$')

    for line_num, desired_spacing in spacing_map.items():
        if line_num >= len(lines):
            continue

        line = lines[line_num]
        match = pattern.match(line)

        if match:
            code_part, current_spaces, comment_part = match.groups()
            # Replace with desired spacing
            lines[line_num] = f'{code_part}{" " * desired_spacing}{comment_part}'

    return '\n'.join(lines)


def process_file(file_path: Path) -> bool:
    """
    Process a single Python file to align dictionaries.

    Returns True if file was modified, False otherwise.
    """
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f'Error reading {file_path}: {e}', file=sys.stderr)
        return False

    original_content = content
    lines = content.split('\n')

    # Find all dictionary literals
    dict_locations = find_dict_literals(content)

    # Sort by start line in reverse order to maintain line numbers while modifying
    dict_locations.sort(key=lambda x: x[0], reverse=True)

    for start_line, end_line, dict_content in dict_locations:
        aligned = align_dict(dict_content)

        if aligned != dict_content:
            # Replace the dictionary in the lines
            aligned_lines = aligned.split('\n')
            lines[start_line : end_line + 1] = aligned_lines

    new_content = '\n'.join(lines)

    # Only write if content changed
    if new_content != original_content:
        try:
            file_path.write_text(new_content, encoding='utf-8')
            return True
        except Exception as e:
            print(f'Error writing {file_path}: {e}', file=sys.stderr)
            return False

    return False


def main():
    """Main entry point for the dictionary alignment formatter."""
    parser = argparse.ArgumentParser(
        description='Align dictionary values in Python files'
    )
    parser.add_argument('files', nargs='+', type=Path, help='Python files to format')
    parser.add_argument(
        '--check',
        action='store_true',
        help='Check if files would be modified without writing changes',
    )
    parser.add_argument(
        '--quiet', action='store_true', help='Suppress output except errors'
    )

    args = parser.parse_args()

    modified_files = []

    for file_path in args.files:
        if not file_path.exists():
            print(f'File not found: {file_path}', file=sys.stderr)
            continue

        if not file_path.suffix == '.py':
            continue

        if args.check:
            # Read and check without modifying
            content = file_path.read_text(encoding='utf-8')
            original = content
            lines = content.split('\n')
            dict_locations = find_dict_literals(content)
            dict_locations.sort(key=lambda x: x[0], reverse=True)

            for start_line, end_line, dict_content in dict_locations:
                aligned = align_dict(dict_content)
                if aligned != dict_content:
                    aligned_lines = aligned.split('\n')
                    lines[start_line : end_line + 1] = aligned_lines

            if '\n'.join(lines) != original:
                modified_files.append(file_path)
        else:
            # Process and modify
            if process_file(file_path):
                modified_files.append(file_path)

    if not args.quiet and modified_files:
        action = 'would be reformatted' if args.check else 'reformatted'
        for file_path in modified_files:
            print(f'{file_path}: {action}')

    # Exit with error code if files would be modified (for CI/CD)
    if args.check and modified_files:
        sys.exit(1)

    sys.exit(0)


if __name__ == '__main__':
    main()

