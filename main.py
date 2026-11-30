"""
# Entry validated: output is 1-140 chars, one line, deterministic.
Entrypoint script that writes a specific text line to an output directory specified by
MAKEFUN_OUTPUT_DIR (defaulting to /output) as entry.txt, validates the content,
and prints the output path and character count.
"""

import os
import sys

LINE = "You type for three hours about quarterly logistics and then act shocked when I reassign the space bar to my left hip."


def main():
    # Prepare content with a single trailing newline
    content = LINE + "\n"

    # Validation rule:
    # Raise ValueError unless (1 <= len(content) <= 140 and content.strip()):
    # - 1 to 140 characters total including the newline
    # - must not be only whitespace
    # - must contain exactly one line
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content failed validation rules.")

    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line.")

    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Write to primary output directory
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort write to /output if out_dir is different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            fallback_path = os.path.join("/output", "entry.txt")
            with open(fallback_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    # Print output path and character count
    print(f"{primary_path} {len(content)}")


if __name__ == "__main__":
    main()
