def tempF(celcius):
    fahrenheit = (9 / 5) * celcius + 32

    return fahrenheit


celcius = float(input("Enter temperature in C to convert to F: "))
print(celcius, "C =", f"{tempF(celcius):#.3g}", "F")
