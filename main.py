def reverse_bits(n):
    binary = bin(n)[2:]

    reversed_binary = binary[::-1]
    reversed_number = int(reversed_binary, 2)

    return reversed_number


num = int(input("Enter a number: "))

result = reverse_bits(num)

print("Original number:", num)
print("Binary form:", bin(num)[2:])
print("Reversed binary:", bin(result)[2:])
print("Number after reversing bits:", result)
