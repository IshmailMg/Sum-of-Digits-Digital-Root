def digital_root(n):
    while n > 9:
        sum = 0
        for num in str(n):
            sum += int(num)
        n = sum
    return sum
print(digital_root(17))