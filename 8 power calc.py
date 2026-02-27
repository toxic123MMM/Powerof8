def is_power_of_8(n):
    if n < 1:
        return False
    while n > 1:
        if n % 8 != 0:
            return False
        n = n // 8
    return True

num = int(input("Enter a number: "))
if is_power_of_8(num):
    print("Power of 8")
else:
    print("Not a power of 8")