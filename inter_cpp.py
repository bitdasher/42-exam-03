#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <algorithm>
#include <iostream>
#include <string>

void ft_inter(const std::string &s1, const std::string &s2)
{
    for (auto it1 = s1.begin(); it1 != s1.end(); ++it1)
    {
        auto prev = std::find(s1.begin(), it1, *it1);
        auto it2 = std::find(s2.begin(), s2.end(), *it1);

        if (prev == it1 && it2 != s2.end())
            std::cout << *it1;
    }
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 0;
    else
    {
        const std::string s1 = *++argv;
        const std::string s2 = *++argv;
        ft_inter(s1, s2);
        return 0;
    }
}
"""

def inter(s1: str, s2: str) -> str:
    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, s1, s2], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(inter("hello", "world")))  # Output: 'lo'
    print(repr(inter("banana", "band")))  # Output: 'ban'
    print(repr(inter("abcabc", "bc")))  # Output: 'bc'
    print(repr(inter("abc", "xyz")))  # Output: ''
    print(repr(inter("", "abc")))  # Output: ''
