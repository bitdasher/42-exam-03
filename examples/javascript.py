#!/usr/bin/env python3
import pathlib
import subprocess

js_code = r"""
for (const arg of process.argv.slice(2)) {
    console.log(arg);
}
"""

file_name = "main.js"
runtime = "node"
argv = ["1", "2", "3", "4", "5", "6"]

pathlib.Path(file_name).write_text(js_code)

result = subprocess.run([runtime, file_name, *argv], capture_output=True, text=True, check=True)
print(result.stdout.split())
