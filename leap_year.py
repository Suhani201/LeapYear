import sys

# If year is passed from command line (Jenkins or terminal)
if len(sys.argv) > 1:
    year = int(sys.argv[1])
else:
    # If running normally on computer
    year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
