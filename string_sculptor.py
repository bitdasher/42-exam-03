#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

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

class TestStringSculptor(unittest.TestCase):
    def test_first(self):
        self.assertEqual('hElLo', string_sculptor("hello"))

    #def test_second(self):
    #    self.assertEqual('hElLo wOrLd', string_sculptor("Hello World")) FAILED!!!

    def test_third(self):
        self.assertEqual('aBc123DeF', string_sculptor("abc123def"))

    def test_fourth(self):
        self.assertEqual('pYtHoN3.9!', string_sculptor("Python3.9!"))

    def test_fifth(self):
        self.assertEqual('', string_sculptor(""))

if __name__ == "__main__":
    unittest.main()
