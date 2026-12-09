#PiApproximation


"""This program prompts the user for an error tolerance called error. We are finding
the minimum number of terms required to get an approximation of pi accurate with
our error tolerance."""

error = float(input("Input error tolerance:"))


print("Number of terms \t \t Pi Approximation")

num_terms = 1

approx = 3.14159265358979

PI_approximation = 0


error1 = abs(approx - PI_approximation)




while error1 >= error:
    PI_end = 4 * ((-1) ** (num_terms + 1)) / ((2 * num_terms) - 1)
    PI_approximation += PI_end
    print(num_terms, "\t \t \t \t \t \t", PI_approximation)
    num_terms += 1
    error1 = abs(approx - PI_approximation)
print()
