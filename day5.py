from aocd import data
import math

buttons = data.split(" ")
buttons.append("[no]")

def handle_button(button, number):
    # Remove brackets[] around button
    button = button[1:len(button) - 1]

    if button.find("*") != -1:
        return number * int(button[1:])

    elif button.find("/") != -1:
        return math.floor(number / int(button[1:]))

    elif button.find("->") != -1:
        return int(str(number).replace(button[0:button.find("-")], button[button.find(">") + 1:]))

    elif button == "oct":
        # oct has 0o at beginning
        return int(oct(number)[2:])

    elif button == "bksp":
        number = str(number)
        if len(number) == 1:
            return 0
        else:
            return int(number[:len(number) - 1])

    elif button == "no":
        return number
    
    else:
        number = str(number)

        if number == "0":
            return int(button)
        else:
            return int(number + button)

def part1(buttons):
    final_numbers = []

    for button in buttons:
        for button2 in buttons:
            for button3 in buttons:
                number = 0

                number = handle_button(button, number)
                number = handle_button(button2, number)
                number = handle_button(button3, number)

                if number not in final_numbers:
                    final_numbers.append(number)

                continue

    return sum(final_numbers)

print(part1(buttons))

def part2(buttons):
    final_numbers = [0]

    for number in final_numbers:
        for button in buttons:
            new_number = handle_button(button, number)

            if new_number not in final_numbers and len(str(new_number)) <= 4:
                final_numbers.append(new_number)

    result = 0

    return sum(final_numbers)

print(part2(buttons))
    
        