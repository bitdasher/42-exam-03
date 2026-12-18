#!/usr/bin/env python3
import pathlib
import subprocess

java_code = r"""
public class Main {
    public static void main(String[] args) {
        for (String arg : args) {
            System.out.println(arg);
        }
    }
}
"""

file_name = "Main.java"
compiler = "javac"
runtime = "java"
argv = ["1", "2", "3", "4", "5", "6"]

pathlib.Path(file_name).write_text(java_code)
subprocess.run([compiler, file_name], check=True)

result = subprocess.run([runtime, "Main", *argv], capture_output=True, text=True, check=True)
print(result.stdout.split())
