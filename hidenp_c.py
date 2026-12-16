#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

c_code = r"""
#include <stdio.h>

int ft_hidenp(char *s1, char *s2)
{
    while (*s2)
    {
        if (*s1 && *s1 == *s2)
            s1++;
        s2++;
    }

    if (!*s1)
        return 1;
    else
        return 0;
}

int main(int argc, char **argv)
{
        if (argc != 3)
                return 0;
        else
        {
                char *s1 = *++argv;
                char *s2 = *++argv;
                int status = ft_hidenp(s1, s2);
                return status;
        }
}
"""

def hidenp(small: str, big: str) -> bool:

    file_name = "main.c"
    executable = "./a.out"
    compiler = "clang"

    pathlib.Path(file_name).write_text(c_code)
    subprocess.run([compiler, file_name], check=True)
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
