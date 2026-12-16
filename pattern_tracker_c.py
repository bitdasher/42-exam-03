#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

c_code = r"""
#include <ctype.h>

int ft_pattern_tracker(char *str)
{
    int count = 0;

    while (*str && *(str + 1))
    {
        if (isdigit(*str) && *(str + 1) == *str + 1)
            count++;
        str++;
    }

    return count;
}

int main(int argc, char **argv)
{
    if (argc != 2)
        return 1;
    else
    {
        int count = ft_pattern_tracker(*++argv);
        return count;
    }
}
"""

def pattern_tracker(text: str) -> int:

    # 1. Store the filename in a variable
    file_name = "main.c"
    executable = "./a.out"
    compiler = "clang"

    pathlib.Path(file_name).write_text(c_code)
    subprocess.run([compiler, file_name], check=True)
    result = subprocess.run([executable, text])
    returncode = result.returncode
    return returncode

class TestPatternTracker(unittest.TestCase):
    def test_first(self):
        self.assertEqual(2, pattern_tracker("123"))

    def test_second(self):
        self.assertEqual(2, pattern_tracker("12a34"))

    def test_third(self):
        self.assertEqual(0, pattern_tracker("987654321"))

    def test_fourth(self):
        self.assertEqual(7, pattern_tracker("01234567"))

    def test_fifth(self):
        self.assertEqual(0, pattern_tracker("abc"))

    def test_sixth(self):
        self.assertEqual(0, pattern_tracker("1a2b3c4"))

    def test_seventh(self):
        self.assertEqual(2, pattern_tracker("112233"))


if __name__ == "__main__":
    unittest.main()
