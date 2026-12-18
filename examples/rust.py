#!/usr/bin/env python3
import pathlib
import subprocess

rust_code = r"""
use std::env;

fn main() {
    for arg in env::args().skip(1) {
        println!("{arg}");
    }
}
"""

file_name = "main.rs"
compiler = "rustc"
executable = "./main"
argv = ["1", "2", "3", "4", "5", "6"]

pathlib.Path(file_name).write_text(rust_code)
subprocess.run([compiler, file_name, "-o", executable], check=True)

result = subprocess.run([executable, *argv], capture_output=True, text=True, check=True)
print(result.stdout.split())
