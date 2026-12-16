#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <iostream>
#include <algorithm>
#include <charconv>
#include <stdexcept>
#include <string>
#include <array>

char ft_to_upper(char c)
{
    return std::toupper(c);
}

bool is_valid_base(int base)
{
    if (base >= 2 && base <= 36)
        return true;
    else
        return false;
}

std::string ft_convert_base(const std::string &str, int &from_base, int &to_base)
{
    if (!is_valid_base(from_base) || !is_valid_base(to_base))
        throw std::invalid_argument("base must be between 2 and 36");

    // stoll skips leading spaces, reads the sign and parses the digits in from_base
    std::size_t pos = 0;
    long long value = std::stoll(str, &pos, from_base);
    if (pos != str.size())
        throw std::invalid_argument("invalid digit");

    // to_chars writes the value in to_base (lowercase), so uppercase it afterwards
    std::array<char, 72> buf{};
    auto conversion_status = std::to_chars(buf.data(), buf.data() + buf.size(), value, to_base);
    if (conversion_status.ec != std::errc{}) //is error code found?
        throw std::runtime_error("conversion failed");

    std::string result(buf.data(), conversion_status.ptr);
    std::transform(result.begin(), result.end(), result.begin(), ft_to_upper);
        return result;
}

int main(int argc, char **argv)
{
    if (argc != 4)
    {
        std::cout << "ERROR";
        return 1;
    }
    try
    {
        std::string str = *++argv, number{};
        int from_base = std::stoi(*++argv);
        int to_base = std::stoi(*++argv);
        number = ft_convert_base(str, from_base, to_base);
        std::cout << number;
    }
    catch (const std::exception &)
    {
        std::cout << "ERROR";
        return 1;
    }
    return 0;
}
"""

def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    file_name = "main.cpp"
    compiler = "clang++"
    executable = "./a.out"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run([executable, number, str(from_base), str(to_base)], capture_output=True, text=True)
    stdout = result.stdout
    return stdout

class TestAtoiBase(unittest.TestCase):
    def test_first(self):
        self.assertEqual("10", number_base_converter("1010", 2, 10))

    def test_second(self):
        self.assertEqual("255", number_base_converter("FF", 16, 10))

    def test_third(self):
        self.assertEqual("FF", number_base_converter("255", 10, 16))

    def test_fourth(self):
        self.assertEqual("1111011", number_base_converter("123", 10, 2))

    def test_fifth(self):
        self.assertEqual("35", number_base_converter("Z", 36, 10))

    def test_sixth(self):
        self.assertEqual("Z", number_base_converter("35", 10, 36))

    def test_seventh(self):
        self.assertEqual("ERROR", number_base_converter("123", 1, 10))

    def test_eighth(self):
        self.assertEqual("ERROR", number_base_converter("G", 16, 10))

    def test_nineth(self):
        self.assertEqual("-10", number_base_converter("  \t-1010", 2, 10))

if __name__ == "__main__":
    unittest.main()
