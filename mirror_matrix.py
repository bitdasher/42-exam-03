#!/usr/bin/env python3
import subprocess
import pathlib
import unittest

cpp_code = r"""
#include <iostream>
#include <string>
#include <vector>

void ft_mirror_matrix(const std::vector<std::string> &args)
{
    auto itr = args.begin();
    const int cols = std::stoi(*++itr);
    const std::vector<std::string> cells(++itr, args.end());
    std::string line{};
    int count = 0;

    for (const auto &cell : cells)
    {
        if (!line.empty())
            line.insert(0, " ");
        line.insert(0, cell);

        count++;

        if (count == cols)
        {
            std::cout << line << std::endl;
            line.clear();
            count = 0;
        }
    }
}

int main(int argc, char **argv)
{
    if (argc < 3)
        return 0;
    else
    {
        std::vector<std::string> args{};
        while(*++argv)
            args.push_back(*argv);
        ft_mirror_matrix(args);
        return 0;
    }
}
"""

def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:

    if not matrix:
        return []

    file_name = "main.cpp"
    executable = "./a.out"
    compiler = "clang++"
    flags = "-std=c++2b"

    pathlib.Path(file_name).write_text(cpp_code)
    subprocess.run([compiler, flags, file_name], check=True)
    command = [executable, str(len(matrix)), str(len(matrix[0]))]

    for row in matrix:
        for item in row:
            command.append(str(item))

    result = subprocess.run(command, capture_output=True, text=True)

    mirrored = []
    for line in result.stdout.splitlines():
        numbers = []
        for word in line.split():
            numbers.append(int(word))
        if numbers:
            mirrored.append(numbers)
    return mirrored

class TestMirrorMatrix(unittest.TestCase):
    def test_first(self):
        self.assertEqual([[3,2,1],[6,5,4]], mirror_matrix([[1, 2, 3], [4, 5, 6]]))

    def test_second(self):
        self.assertEqual([[2,1],[4,3],[6,5]], mirror_matrix([[1, 2], [3, 4], [5, 6]]))

    def test_third(self):
        self.assertEqual([[7]], mirror_matrix([[7]]))

    def test_fourth(self):
        self.assertEqual([[4,3,2,1]], mirror_matrix([[1, 2, 3, 4]]))

    def test_fifth(self):
        self.assertEqual([[-2,-1],[-4,-3]], mirror_matrix([[-1, -2], [-3, -4]]))

if __name__ == "__main__":
    unittest.main()
