#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <algorithm>
#include <iostream>
#include <iterator>
#include <string>
#include <vector>

int ft_stoi(const std::string &s)
{
    return std::stoi(s);
}

void ft_shadow_merge(std::vector<std::string> &args)
{
    std::vector<int> arr(args.size());
    auto itr = arr.begin();
    std::transform(args.begin(), args.end(), itr, ft_stoi);

    auto first  = itr + 2;
    auto middle = first + *itr;
    auto last   = middle + *(itr + 1);

    std::inplace_merge(first, middle, last);
    for (auto it = first; it != last; ++it)
        std::cout << *it << " ";
}


int main(int argc, char **argv)
{
    if (argc < 3)
        std::cout << std::endl;
    else
    {
        std::vector<std::string> args{};
        while(*++argv)
            args.push_back(*argv);
        ft_shadow_merge(args);
    }
}
"""

def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name, flags], check=True)
    cmd_args = [
        executable,
        str(len(list1)),
        str(len(list2)),
        *map(str, list1),
        *map(str, list2)
    ]

    result = subprocess.run(cmd_args, capture_output=True, text=True)

    stdout = result.stdout.split()
    return list(map(int, stdout))

class TestShadowMerge(unittest.TestCase):
    def test_first(self):
        self.assertEqual([1, 2, 3, 4, 5, 6], shadow_merge([1, 3, 5], [2, 4, 6]))

    def test_second(self):
        self.assertEqual([1, 2, 3, 4, 5, 6], shadow_merge([1, 2, 3], [4, 5, 6]))

    def test_third(self):
        self.assertEqual([1, 2, 3, 4], shadow_merge([1], [2, 3, 4]))

    def test_fourth(self):
        self.assertEqual([1, 2, 3], shadow_merge([], [1, 2, 3]))

    def test_fifth(self):
        self.assertEqual([1, 1, 1, 2, 3, 3], shadow_merge([1, 1, 2], [1, 3, 3]))

if __name__ == "__main__":
    unittest.main()
