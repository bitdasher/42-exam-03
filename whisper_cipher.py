#!/usr/bin/env python3
import subprocess
import pathlib

cpp_code = r"""
#include <algorithm>
#include <iostream>
#include <string>

constexpr unsigned char CASE_BIT = 0x20;    // 'A'..'Z' vs 'a'..'z'
constexpr unsigned char CASE_MASK = 0xE0;   // top 3 bits: preserves ASCII case
constexpr unsigned char ALPHA_MASK = 0x1F;  // low 5 bits: letter index 1..26
constexpr int ALPHABET_SIZE = 26;

char ft_shift_char(unsigned char c, int shift)
{
    const unsigned char lower = static_cast<unsigned char>(c | CASE_BIT);
    if (lower < 'a' || lower > 'z')
        return static_cast<char>(c);

    const int masked = c & ALPHA_MASK;
    const int zero_based = masked - 1;
    const int total = zero_based + shift;
    const int shifted = total % ALPHABET_SIZE;
    const int index = shifted + 1;

    return static_cast<char>((c & CASE_MASK) | index);
}

void ft_whisper_cipher(std::string& str, int shift)
{
    shift %= ALPHABET_SIZE;
    if (shift < 0)
        shift += ALPHABET_SIZE;

    std::transform(str.begin(), str.end(), str.begin(), [shift](unsigned char c) {
        return ft_shift_char(c, shift);
    });

    std::cout << str;
}

int main(int argc, char **argv)
{
    if (argc < 3)
        return 0;
    else
    {
        std::string str = *++argv;
        int number = std::stoi(*++argv);
        ft_whisper_cipher(str, number);
        return 0;
    }
}
"""

def whisper_cipher(text: str, shift: int) -> str:

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code);
    subprocess.run([compiler, flags, file_name], check=True)
    result = subprocess.run(
        [executable, text, str(shift)], capture_output=True, text=True
    )

    stdout = result.stdout
    return stdout


if __name__ == "__main__":
    print(repr(whisper_cipher("hello", 3)))  # Output: 'khoor'
    print(repr(whisper_cipher("Hello World!", 1)))  # Output: 'Ifmmp Xpsme!'
    print(repr(whisper_cipher("xyz", 3)))  # Output: 'abc'
    print(repr(whisper_cipher("ABC123def", 5)))  # Output: 'FGH123ijk'
    print(repr(whisper_cipher("", 10)))  # Output: ''
    print(repr(whisper_cipher("abc", -3)))  # Output: 'xyz'
