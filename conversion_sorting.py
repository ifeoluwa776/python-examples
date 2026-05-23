# Conversion and Sorting

number_string = "100"

converted_number = int(number_string)

print(converted_number)
print(type(converted_number))

float_number = float(converted_number)

print(float_number)

text_number = str(float_number)

print(text_number)
print(type(text_number))

numbers = [9, 2, 7, 1, 5]

numbers.sort()
print(numbers)

sorted_numbers = sorted(numbers, reverse=True)
print(sorted_numbers)