from textwrap import wrap

with open("../data/day04.txt", "r") as file:
    barcodes = file.readlines()

barcodes = [barcode.strip("\n") for barcode in barcodes]

# Part 1
def length_viable(barcode, n):
    candidate = [None] * n
    chunks = wrap(barcode, n)
    for chunk in chunks:
        for (char, i) in zip(chunk, range(n)):
            if char == "?":
                continue
            if candidate[i] is None:
                candidate[i] = char
                continue
            if char != candidate[i]:
                return False
    
    return True

def short_bar_length(barcode):
    for l in range(1, len(barcode) + 1):
        if length_viable(barcode, l):
            return l

print(sum([short_bar_length(barcode) for barcode in barcodes]))


# Part 2
big_barcode = "".join(barcodes)

print(short_bar_length(big_barcode))
