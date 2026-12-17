#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <utility>
#include <vector>
#include <string>
#include <array>

int bracket_validator(std::string &str)
{
     constexpr std::array<std::pair<char, char>, 3> brackets{{
         {'(', ')'},
         {'[', ']'},
         {'{', '}'}
         }};
     std::vector<char> validator{};

     for (char chr: str)
     {
         for (const auto &[opener, closer]: brackets)
         {
             if (chr == opener)
             {
                 validator.push_back(closer);
                 break;
             }
             if (chr == closer)
             {
                 if (validator.empty() || validator.back() != closer)
                     return 0;
                 validator.pop_back();
                 break;
             }
         }
     }

     if (validator.empty())
         return 1;
     else
         return 0;

}

int main(int argc, char **argv)
{
     if (argc < 2)
         return 0;
     else
     {
         std::string str = *++argv;
         int status = bracket_validator(str);
         return status;
     }
}

"""

def bracket_validator(s: str) -> bool:
    compiler = "clang++"
    flags = "-std=c++2b"
    file_name = "main.cpp"
    executable = "./a.out"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, file_name, flags], check=True)
    status = subprocess.run([executable, s], capture_output=True, text=True)
    return status.returncode == 1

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
