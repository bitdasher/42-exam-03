#!/usr/bin/env python3
import pathlib
import subprocess

go_code = r"""
package main

import (
	"fmt"
	"os"
)

func main() {
	for _, arg := range os.Args[1:] {
		fmt.Println(arg)
	}
}
"""

file_name = "main.go"
compiler = "go"
executable = "./main"
argv = ["1", "2", "3", "4", "5", "6"]

pathlib.Path(file_name).write_text(go_code)
subprocess.run([compiler, "build", "-o", executable, file_name], check=True)

result = subprocess.run([executable, *argv], capture_output=True, text=True, check=True)
print(result.stdout.split())
