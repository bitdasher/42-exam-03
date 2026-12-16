#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <array>
#include <numeric>
#include <string>
#include <utility>

std::string bracket_validator(std::string stack, char current_character)
{
    constexpr std::array<std::pair<char, char>, 3> bracket_pairs{{
        {'(', ')'},
        {'[', ']'},
        {'{', '}'},
    }};

    if (stack == "#")
        return "#";

    for (const auto& [opener, closer] : bracket_pairs)
    {
        if (current_character == opener)
        {
            stack.push_back(current_character);
            return stack;
        }

        if (current_character == closer)
        {
            if (stack.empty() || stack.back() != opener)
                return "#";

            stack.pop_back();
            return stack;
        }
    }

    return stack;
}

int bracket_checker(const std::string& str)
{
    std::string empty_str{};
    std::string bracket_stack = std::accumulate(str.begin(), str.end(), empty_str, bracket_validator);

    if (bracket_stack.empty())
        return 0;
    else
        return 1;
}

int main(int argc, char** argv)
{
    if (argc < 2)
        return 0;
    else
    {
        std::string str = *++argv;
        int status = bracket_checker(str);
        return status;
    }
}
"""

def bracket_validator(s: str) -> bool:
    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++17"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, s])
    returncode = result.returncode
    return returncode == 0


if __name__ == "__main__":
    print(bracket_validator("()"))  # True
    print(bracket_validator("()[]{}"))  # True
    print(bracket_validator("(]"))  # False
    print(bracket_validator("([)]"))  # False
    print(bracket_validator("{[]}"))  # True
    print(bracket_validator("hello(world)"))  # True
    print(bracket_validator("((())"))  # False
    print(bracket_validator(""))  # True
