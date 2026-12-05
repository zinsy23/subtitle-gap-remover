#!/usr/bin/env python3
import sys
import re
import os
import glob


def srt_to_txt(srt_path):
    txt_path = os.path.splitext(srt_path)[0] + ".txt"

    try:
        with open(srt_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        with open(srt_path, 'r', encoding='latin-1') as f:
            content = f.read()

    content = re.sub(r'\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}', '', content)
    content = re.sub(r'^[0-9]+$', '', content, flags=re.MULTILINE)
    content = content.replace('<b>', '')
    content = content.replace('</b>', '')

    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Written to {txt_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python srt_to_txt.py <file_path(s)>")
        print("  file_path(s): Path(s) to SRT file(s), wildcards accepted")
        sys.exit(1)

    files_to_process = []
    for arg in sys.argv[1:]:
        expanded = glob.glob(arg)
        if expanded:
            files_to_process.extend(expanded)
        else:
            print(f"Warning: No files found matching '{arg}'")

    if not files_to_process:
        print("No files to process.")
        sys.exit(1)

    for file_path in files_to_process:
        if os.path.isfile(file_path):
            srt_to_txt(file_path)
        else:
            print(f"Warning: '{file_path}' is not a file.")
