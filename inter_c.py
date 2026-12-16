#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

c_code = r"""
#include <unistd.h>

int ft_strchr(char *s2, char s1)
{
    while (*s2 && *s2 != s1)
        s2++;
    return (*s2 == s1);
}

void ft_inter(char *s1, char *s2)
{
    char *start = s1, *ptr = s1;

    while (*s1)
    {
        ptr = start;
        while (s1 > ptr && *ptr != *s1)
            ptr++;

        if (ptr == s1 && ft_strchr(s2, *s1))
            write(1, s1, 1);
        s1++;
    }
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 0;
    else
    {
        char *s1 = *++argv;
        char *s2 = *++argv;
        ft_inter(s1, s2);
    }
    return 0;
}
"""

def inter(s1: str, s2: str) -> str:
    file_name = "main.c"
    executable = "./a.out"
    compiler = "clang"

    pathlib.Path(file_name).write_text(c_code)
    subprocess.run([compiler, file_name], check=True)
    result = subprocess.run([executable, s1, s2], capture_output=True, text=True)
    stdout = result.stdout
    return stdout

class TestInter(unittest.TestCase):
    def test_first(self):
        self.assertEqual('lo', inter("hello", "world"))

    def test_second(self):
        self.assertEqual('ban', inter("banana", "band"))

    def test_third(self):
        self.assertEqual('bc', inter("abcabc", "bc"))

    def test_fourth(self):
        self.assertEqual('', inter("abc", "xyz"))

    def test_fifth(self):
        self.assertEqual('', inter("", "abc"))

if __name__ == "__main__":
    unittest.main()
