#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <numeric>
#include <string>

std::string bracket_validator(std::string stack, char current_character)
{
    static const std::string openers = "([{", closers = ")]}";

    if (stack == "#")
        return "#";

    if (openers.find(current_character) != std::string::npos)
    {
        stack.push_back(current_character);
        return stack;
    }

    int closers_index = closers.find(current_character);
    if (closers_index != std::string::npos)
    {
        if (stack.empty() || openers.find(stack.back()) != closers_index)
            return "#";
        else
            stack.pop_back();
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

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, file_name])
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
