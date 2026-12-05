with open("../data/day05.txt", "r") as file:
    buttons = file.readline().replace("[", "").replace("]", "").split()

# Part 1
def number_button_factory(A):
    def number_button(n):
        return n * 10 + A
    return number_button

def number_mult_factory(A):
    def number_mult(n):
        return n * A
    return number_mult

def number_div_factory(A):
    def number_div(n):
        return n // A
    return number_div

def number_replace_factory(A, B):
    def number_replace(n):
        n_string = str(n)
        return int(n_string.replace(str(A), str(B)))
    return number_replace

def oct(n):
    if n < 8:
        return n
    return int(str(oct(n // 8)) + str(n % 8))

def bksp(n):
    return n // 10

def button_function_factory(button_text):
    if button_text == "oct":
        return oct
    if button_text == "bksp":
        return bksp
    r_nums = button_text.split("->")
    if len(r_nums) == 2:
        return number_replace_factory(int(r_nums[0]), int(r_nums[1]))
    if button_text[0] == "*":
        return number_mult_factory(int(button_text[1]))
    if button_text[0] == "/":
        return number_div_factory(int(button_text[1]))
    return number_button_factory(int(button_text[0]))

funcs = [button_function_factory(button_text) for button_text in buttons]

def next_press(displays, funcs):
    next_generation = set([])
    for display in displays:
        for button_function in funcs:
            next_generation.add(button_function(display))
    return next_generation

first = next_press({0}, funcs)
second = next_press(first, funcs)
third = next_press(second, funcs)

print(sum(third))

# Part 2
def next_press_keep(displays, funcs):
    next_generation = set([])
    for display in displays:
        for button_function in funcs:
            new_display = button_function(display)
            if new_display < 10000:
                next_generation.add(new_display)
    return next_generation.union(displays)

displays = {0}

while True:
    new_displays = next_press_keep(displays, funcs)
    if displays == new_displays:
        break
    displays = new_displays

print(sum(displays))
