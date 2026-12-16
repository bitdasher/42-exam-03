#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <algorithm>
#include <string>

int ft_hidenp(const std::string &s1, const std::string &s2)
{
    auto itr = s2.begin();

    for (char chr : s1)
    {
        itr = std::find(itr, s2.end(), chr);
        if (itr == s2.end())
            return 0;
        itr++;
    }
    return 1;
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 0;
    else
    {
        std::string s1 = *++argv;
        std::string s2 = *++argv;
        int status = ft_hidenp(s1, s2);
        return status;
    }
    return 0;
}
"""

def hidenp(small: str, big: str) -> bool:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, small, big])
    returncode = result.returncode
    return returncode == 1

class TestHideNP(unittest.TestCase):
    def test_first(self):
        self.assertEqual(True, hidenp("abc", "a1b2c3"))

    def test_second(self):
        self.assertEqual(True, hidenp("ace", "abcde"))

    def test_third(self):
        self.assertEqual(False, hidenp("aec", "abcde"))

    def test_fourth(self):
        self.assertEqual(True, hidenp("", "abc"))

    def test_fifth(self):
        self.assertEqual(False, hidenp("abc", "ab"))

    def test_sixth(self):
        self.assertEqual(False, hidenp("aaaa", "aaa"))

    def test_seventh(self):
        self.assertEqual(True, hidenp("sing", "subsequence testing"))

if __name__ == "__main__":
    unittest.main()
