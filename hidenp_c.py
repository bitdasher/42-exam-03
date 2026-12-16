#!/usr/bin/env python3
import subprocess
import pathlib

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


if __name__ == "__main__":
    print(hidenp("abc", "a1b2c3"))  # Output: True
    print(hidenp("ace", "abcde"))  # Output: True
    print(hidenp("aec", "abcde"))  # Output: False
    print(hidenp("", "abc"))  # Output: True
    print(hidenp("abc", "ab"))  # Output: False
    print(hidenp("aaaa", "aaa"))  # Output: False
    print(hidenp("sing", "subsequence testing"))  # Output: True
