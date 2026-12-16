#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

int vowel_count(const std::string& str)
{
    int counter = 0;
    const std::string vowels = "aeiou";
    for (auto chr : str)
        if (vowels.find(std::tolower(chr)) != std::string::npos)
            counter++;
    return counter;
}

bool cryptic_sort(const std::string& current_string, const std::string& next_string)
{
    if (next_string.size() != current_string.size())
        return next_string.size() > current_string.size();

    for (auto it1 = current_string.begin(), it2 = next_string.begin();
         it1 != current_string.end() && it2 != next_string.end();
         ++it1, ++it2)
        if (std::tolower(*it2) != std::tolower(*it1))
            return std::tolower(*it2) > std::tolower(*it1);

    return vowel_count(next_string) > vowel_count(current_string);
}

int main(int argc, char** argv)
{
    if (argc < 2)
    	return -1;
    else
    {
        std::vector<std::string> args {};
        while(*++argv)
            args.push_back(*argv);

        std::stable_sort(args.begin(), args.end(), cryptic_sort);

        for (std::string &str: args)
            std::cout << str << std::endl;
    }
    return 0;
}
"""

def cryptic_sorter(strings: list[str]) -> list[str]:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable] + strings, capture_output=True, text=True)
    stdout = result.stdout
    return stdout.splitlines()

class TestCrypticSorter(unittest.TestCase):
    def test_first(self):
        self.assertEqual(["cat", "dog", "apple", "banana", "elephant"], cryptic_sorter(["apple", "cat", "banana", "dog", "elephant"]))

    def test_second(self):
        self.assertEqual(["aaa", "AAA", "bbb", "BBB"], cryptic_sorter(["aaa", "bbb", "AAA", "BBB"]))

    def test_third(self):
        self.assertEqual(["hi", "test", "hello", "world"], cryptic_sorter(["hello", "world", "hi", "test"]))

    def test_fourth(self):
        self.assertEqual([], cryptic_sorter([]))

    def test_fifth(self):
        self.assertEqual([""], cryptic_sorter([""]))

if __name__ == "__main__":
    unittest.main()
