#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <algorithm>
#include <cctype>
#include <string>

char ft_to_lower(char &c)
{
    return std::tolower(c);
}

// remove the spaces, lowercase the rest, then sort
std::string normalize(std::string str)
{
    const char space = ' ';
    auto itr_str_end = std::remove(str.begin(), str.end(), space); //because remove returns the str.end() iterator
    str.erase(itr_str_end, str.end()); //now itr_str_end points to str.end()
    std::transform(str.begin(), str.end(), str.begin(), ft_to_lower);
    std::sort(str.begin(), str.end());
    return str;
}

int ft_anagram(const std::string &current_string, const std::string &next_string)
{
    if (normalize(current_string) == normalize(next_string))
        return 1;
    else
        return 0;
}

int main(int argc, char** argv)
{
    if (argc < 3)
        return 0;
    else
    {
        std::string s1 = *++argv;
        std::string s2 = *++argv;
        return ft_anagram(s1, s2);
    }
}
"""


def anagram(s1: str, s2: str) -> bool:
    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, s1, s2])
    returncode = result.returncode
    return returncode == 1

class TestAnagram(unittest.TestCase):
    def test_first(self):
        self.assertEqual(True, anagram("listen", "silent"))

    def test_second(self):
        self.assertEqual(True, anagram("Triangle", "Integral"))

    def test_third(self):
        self.assertEqual(True, anagram("Dormitory", "Dirty Room"))

    def test_fourth(self):
        self.assertEqual(False, anagram("hello", "world"))

    def test_fifth(self):
        self.assertEqual(True, anagram("", ""))

    def test_sixth(self):
        self.assertEqual(False, anagram("abc", "abcc"))

    def test_seventh(self):
        self.assertEqual(True, anagram("a b", "BA"))

    def test_eighth(self):
        self.assertEqual(False, anagram("a!", "a"))


if __name__ == "__main__":
    unittest.main()
