#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <iostream>
#include <algorithm>

int ft_string_permutation_checker(const std::string &s1, const std::string &s2)
{
    int status = std::is_permutation(s1.begin(), s1.end(), s2.begin(), s2.end());
    return status;
}

int main(int argc, char **argv)
{
    if (argc < 3)
        return 1;
    else
    {
        std::string s1 = *++argv;
        std::string s2 = *++argv;
        int status = ft_string_permutation_checker(s1, s2);
        return status;
    }
}
"""

def string_permutation_checker(s1: str, s2: str) -> bool:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, s1, s2])
    stdout = result.returncode
    return stdout == 1


if __name__ == "__main__":
    print(string_permutation_checker("abc", "bca"))  # Output: True
    print(string_permutation_checker("abc", "def"))  # Output: False
    print(string_permutation_checker("listen", "silent"))  # Output: True
    print(string_permutation_checker("hello", "bello"))  # Output: False
    print(string_permutation_checker("", ""))  # Output: True
    print(string_permutation_checker("a", ""))  # Output: False
    print(string_permutation_checker("Abc", "abc"))  # Output: False
    print(string_permutation_checker("a gentleman", "elegant man"))  # Output: True
