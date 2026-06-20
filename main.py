# Age validation script using exception handling
# This program asks the user for an age, checks whether the input is valid,
# and prints whether the age is even or odd when it is valid.

age_input = input('Enter your age: ').strip()

try:
    if not age_input:
        raise ValueError('No age entered.')

    age = int(age_input)

    if age < 0 or age > 120:
        raise ValueError('Age must be between 0 and 120.')

    print(f'Age entered is valid: {age}')
    if age % 2 == 0:
        print('The age is even.')
    else:
        print('The age is odd.')

except ValueError as error:
    print(f'Error: {error}')
