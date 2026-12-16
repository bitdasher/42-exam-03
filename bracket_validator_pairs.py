#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <array>
#include <string>
#include <utility>
#include <vector>

bool bracket_validator(const std::string &str)
{
    // Every opener pushes the closer it expects; every closer must match
    // the most recent closer still waiting.
    constexpr std::array<std::pair<char, char>, 3> bracket_pairs{{
        {'(', ')'},
        {'[', ']'},
        {'{', '}'},
    }};
    std::vector<char> expected_closers{};

    for (char chr : str)
    {
        for (const auto &[opener, closer] : bracket_pairs)
        {
            if (chr == opener)
            {
                expected_closers.push_back(closer);
                break;
            }
            if (chr == closer)
            {
                //std::vector .back() is the reference to the last element
                if (expected_closers.empty() || expected_closers.back() != closer)
                    return false;
                expected_closers.pop_back();
                break;
            }
        }
    }

    if (!expected_closers.empty())
        return false;
    else
        return true;
}

// Exit code: 0 = balanced, 1 = not balanced
int main(int argc, char **argv)
{
    if (argc < 2)
        return 0;
    else
    {
        std::string str = *++argv;
        if (bracket_validator(str))
            return 0;
        else
            return 1;
    }
}
"""

def bracket_validator(s: str) -> bool:
    compiler = "clang++"
    executable = "./a.out"
    file_name = "main.cpp"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    status = subprocess.run([executable, s])
    return status.returncode == 0

class TestBracketValidator(unittest.TestCase):
    def test_first(self):
        self.assertEqual(True, bracket_validator("()"))

    def test_second(self):
        self.assertEqual(True, bracket_validator("()[]{}"))

    def test_third(self):
        self.assertEqual(False, bracket_validator("(]"))

    def test_fourth(self):
        self.assertEqual(False, bracket_validator("([)]"))

    def test_fifth(self):
        self.assertEqual(True, bracket_validator("{[]}"))

    def test_sixth(self):
        self.assertEqual(True, bracket_validator("hello(world)"))

    def test_seventh(self):
        self.assertEqual(False, bracket_validator("((())"))

    def test_eighth(self):
        self.assertEqual(True, bracket_validator(""))

if __name__ == "__main__":
    unittest.main()
