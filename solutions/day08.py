from math import sqrt, floor

with open("../data/day08.txt", "r") as file:
    input = file.readlines()

seed = input[0].strip("\n").split()[1]
start = int(input[1].strip("\n").split()[2])
length = int(input[2].strip("\n").split()[2])

seed = "abcde"
start = 60
length = 8

# Part1
pwd = seed
N = 1

while len(pwd) < start + length:
    sub = pwd[N-1:(2*N-1)]
    sub = sub[::-1]
    pwd += sub
    N += 1

print(pwd[start-1:start+length-1])

# Part 2
H = 100000000000000 # H for Humongus!

# How many steps? Solve quadratic
N_block = floor(-0.5 + sqrt(0.25 - 2 * (len(seed) - H)))

block_start = len(seed) + N_block * (N_block + 1) // 2 + 1

# 0-indexed
pass_start = H + start - 1 - block_start

# Make pwd string long enough to subset block
pwd = seed
N = 1
while len(pwd) < 2 * N_block:
    sub = pwd[N-1:(2*N-1)]
    sub = sub[::-1]
    pwd += sub
    N += 1

block = pwd[N_block-1:(2*N_block-1)]
block = block[::-1]

print(block[pass_start-1:pass_start+length-1])
