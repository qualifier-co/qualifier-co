#!/bin/bash
# Unified formatter script that runs dictionary alignment followed by Ruff formatting
# This script should be configured in your IDE as the Python formatter

set -e

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
RUFF_CONFIG="$PROJECT_ROOT/.cursor/ruff/ruff.toml"

# Check if running in check mode
CHECK_MODE=false
FILES=()

while [[ $# -gt 0 ]]; do
    case $1 in
        --check)
            CHECK_MODE=true
            shift
            ;;
        *)
            FILES+=("$1")
            shift
            ;;
    esac
done

# If no files provided, exit
if [ ${#FILES[@]} -eq 0 ]; then
    echo "Usage: $0 [--check] <file1> [file2] ..." >&2
    exit 1
fi

# Run dictionary alignment first
if [ "$CHECK_MODE" = true ]; then
    python3 "$SCRIPT_DIR/align_dicts.py" --check "${FILES[@]}"
    ALIGN_EXIT=$?
    
    # Run ruff check (try multiple ways to invoke it)
    RUFF_EXIT=0
    if command -v ruff &> /dev/null; then
        ruff format --check --config "$RUFF_CONFIG" "${FILES[@]}"
        RUFF_EXIT=$?
    elif command -v uvx &> /dev/null; then
        uvx ruff format --check --config "$RUFF_CONFIG" "${FILES[@]}"
        RUFF_EXIT=$?
    elif python3 -m ruff --version &> /dev/null; then
        python3 -m ruff format --check --config "$RUFF_CONFIG" "${FILES[@]}"
        RUFF_EXIT=$?
    else
        echo "Warning: ruff not found. Only dict alignment check was performed." >&2
    fi
    
    # Exit with error if either formatter would make changes
    if [ $ALIGN_EXIT -ne 0 ] || [ $RUFF_EXIT -ne 0 ]; then
        exit 1
    fi
else
    # Process each file individually to preserve comment spacing
    for file in "${FILES[@]}"; do
        # Create temp file for comment spacing data
        TEMP_SPACING="/tmp/.project_comment_spacing_$(basename "$file").json"
        
        # Step 1: Save comment spacing BEFORE any formatting
        python3 "$SCRIPT_DIR/preserve_comments.py" save "$file" "$TEMP_SPACING" || true
        
        # Step 2: Format with ruff first
        if command -v ruff &> /dev/null; then
            ruff format --config "$RUFF_CONFIG" "$file"
        elif command -v uvx &> /dev/null; then
            uvx ruff format --config "$RUFF_CONFIG" "$file"
        elif python3 -m ruff --version &> /dev/null; then
            python3 -m ruff format --config "$RUFF_CONFIG" "$file"
        else
            echo "Warning: ruff not found for $file. Skipping ruff format." >&2
        fi
        
        # Step 3: Restore comment spacing (after ruff, before dict align)
        if [ -f "$TEMP_SPACING" ]; then
            python3 "$SCRIPT_DIR/preserve_comments.py" restore "$file" "$TEMP_SPACING" || true
            rm -f "$TEMP_SPACING"
        fi
        
        # Step 4: Format with dict alignment LAST (won't affect comments)
        python3 "$SCRIPT_DIR/align_dicts.py" "$file"
    done
fi

exit 0

