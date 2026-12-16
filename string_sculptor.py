#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <cctype>
#include <iostream>
#include <string>

void ft_sculpt_char(char &ch)
{
    static int letters = 0;
    const unsigned char uc = ch;

    if (std::isalpha(uc))
    {
        if (letters % 2)
            ch = std::toupper(uc);
        else
            ch = std::tolower(uc);
        letters++;
    }
}

void ft_string_sculptor(std::string &str)
{
    int letters = 0;
    for (char &ch:str)
    	ft_sculpt_char(ch);
    //std::for_each(str.begin(), str.end(), ft_sculpt_char);
    std::cout << str;
}

int main(int argc, char **argv)
{
    if (argc != 2)
        return 0;
    else
    {
        std::string str = *++argv;
        ft_string_sculptor(str);
        return 0;
    }
}
"""

def string_sculptor(text: str) -> str:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, text], capture_output=True, text=True)
    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(string_sculptor("hello")))  # Output: 'hElLo'
    print(repr(string_sculptor("Hello World")))  # Output: 'hElLo wOrLd'
    print(repr(string_sculptor("abc123def")))  # Output: 'aBc123DeF'
    print(repr(string_sculptor("Python3.9!")))  # Output: 'pYtHoN3.9!'
    print(repr(string_sculptor("")))  # Output: ''
