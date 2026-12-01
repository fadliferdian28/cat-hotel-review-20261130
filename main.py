#!/usr/bin/env python3
import os
import sys
import hashlib
import shutil

def main():
    # Read entry.txt next to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, 'entry.txt')
    
    # Check gate: valid UTF-8, 1-159 chars, not only whitespace
    try:
        with open(entry_path, 'rb') as f:
            content = f.read()
        
        # Check UTF-8
        try:
            text = content.decode('utf-8')
        except UnicodeDecodeError:
            print("Entry must be valid UTF-8", file=sys.stderr)
            sys.exit(1)
        
        # Check length and whitespace
        if len(content) == 0 or len(content) > 159:
            print(f"Entry must be 1-159 bytes, got {len(content)}", file=sys.stderr)
            sys.exit(1)
        
        if not content.strip():
            print("Entry cannot be only whitespace", file=sys.stderr)
            sys.exit(1)
            
    except FileNotFoundError:
        print("entry.txt not found", file=sys.stderr)
        sys.exit(1)
    
    # Get output directory
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    output_path = os.path.join(output_dir, 'entry.txt')
    
    # Create output directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Handle same file case
    if os.path.exists(output_path) and os.path.exists(entry_path):
        try:
            if os.path.samefile(entry_path, output_path):
                print("Source and destination are the same file", file=sys.stderr)
                sys.exit(1)
        except:
            pass  # If samefile fails, continue
    
    # Write to output
    try:
        with open(output_path, 'wb') as f:
            f.write(content)
    except Exception as e:
        print(f"Failed to write output: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Verify sha256
    content_hash = hashlib.sha256(content).hexdigest()
    try:
        with open(output_path, 'rb') as f:
            output_hash = hashlib.sha256(f.read()).hexdigest()
    except Exception as e:
        print(f"Failed to verify output: {e}", file=sys.stderr)
        sys.exit(1)
    
    if content_hash != output_hash:
        print("Output does not match source (SHA256 mismatch)", file=sys.stderr)
        sys.exit(1)
    
    sys.exit(0)

if __name__ == '__main__':
    main()
