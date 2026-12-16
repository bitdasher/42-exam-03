#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <iostream>

int echo_validator(const std::string& str)
{
    std::string filtered_str{};
    std::string::const_iterator it_start, it_end;
    for (char ch : str)
        if (std::isalpha(ch))
            filtered_str.push_back(std::tolower(ch));

    if (filtered_str.empty())
        return 0;

    it_start = filtered_str.cbegin();
    it_end = filtered_str.cend() - 1;

    while (it_start < it_end)
    {
        if (*it_start != *it_end)
            return 0;
        it_start++;
        it_end--;
    }
    /*
    for (auto it_start = filtered_str.cbegin(), it_end = filtered_str.cend() - 1; it_start < it_end; ++it_start, --it_end)
        if (*it_start != *it_end)
            return 0;
    */
    return 1;
}

int main(int argc, char **argv)
{
    if (argc < 2)
        return 0;
    else
    {
        std::string str = *++argv;
        int status = echo_validator(str);
        return status;
    }
}
"""

def echo_validator(text: str) -> bool:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, text])
    returncode = result.returncode
    return returncode == 1

class TestEchoValidator(unittest.TestCase):
    def test_first(self):
        self.assertEqual(True, echo_validator("racecar"))

    def test_second(self):
        self.assertEqual(True, echo_validator("A man a plan a canal Panama"))

    def test_third(self):
        self.assertEqual(False, echo_validator("race a car"))

    def test_fourth(self):
        self.assertEqual(True, echo_validator("Was it a car or a cat I saw"))

    def test_fifth(self):
        self.assertEqual(False, echo_validator("hello"))

    def test_sixth(self):
        self.assertEqual(True, echo_validator("Madam Im Adam"))

    def test_seventh(self):
        self.assertEqual(False, echo_validator(""))

if __name__ == "__main__":
    unittest.main()
