#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

void ft_twist_sequence(std::vector<std::string> &args, int &steps_to_rotate)
{
    if (!args.empty())
    {
        auto steps = steps_to_rotate % args.size();
        auto it_start = args.end() - steps;
        std::rotate(args.begin(), it_start, args.end());
    }

    for (const auto &item : args)
        std::cout << item << " ";
}

int main(int argc, char **argv)
{
    if (argc < 2)
        return 0;
    else
    {
        int steps_to_rotate = std::stoi(*++argv);
        std::vector<std::string> args{};
        while(*++argv)
            args.push_back(*argv);
        ft_twist_sequence(args, steps_to_rotate);
        return 0;
    }
}
"""

def twist_sequence(arr: list[int], k: int) -> list[int]:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, str(k), *map(str, arr)], capture_output=True, text=True)
    stdout = result.stdout
    sequence = list(map(int, stdout.split()))
    return sequence

class TestTwistSequence(unittest.TestCase):
    def test_first(self):
        self.assertEqual([4, 5, 1, 2, 3], twist_sequence([1, 2, 3, 4, 5], 2))

    def test_second(self):
        self.assertEqual([3, 1, 2], twist_sequence([1, 2, 3], 1))

    def test_third(self):
        self.assertEqual([1, 2, 3, 4], twist_sequence([1, 2, 3, 4], 0))

    def test_fourth(self):
        self.assertEqual([2, 3, 1], twist_sequence([1, 2, 3], 5))

    def test_fifth(self):
        self.assertEqual([], twist_sequence([], 3))

if __name__ == "__main__":
    unittest.main()
