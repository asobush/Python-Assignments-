Chapter 8 Discussion Problem #1

a) Definite loop vs. Indefinite loop
Definite loop: Runs a fixed number of times.
Indefinite loop: Runs an unknown number of times until a condition.

b) For loop vs. While loop
For loop: Used when the number of repetitions is known; count-controlled.
While loop: Used when repetitions depend on a condition; condition-controlled.

c) Interactive loop vs. Sentinel loop
Interactive loop: Continues based on user input or choice.
Sentinel loop: Stops when a special sentinel value is entered

d) Sentinel loop vs. End-of-file loop
Sentinel loop: Ends when a specific sentinel value appears.
End-of-file loop: Ends automatically when there’s no more data to read from a file.


Chapter 8 Discussion Problem #2
a) not (P and Q)
P	Q	P and Q	not (P and Q)
F	F	F	T
F	T	F	T
T	F	F	T
T	T	T	F

b) (not P) and Q
P	Q	not P	(not P) and Q
F	F	T	F
F	T	T	T
T	F	F	F
T	T	F	F

c) (not P) or (not Q)
P	Q	not P	not Q	(not P) or (not Q)
F	F	T	T	T
F	T	T	F	T
T	F	F	T	T
T	T	F	F	F

d) (P and Q) or R
P	Q	R	P and Q	(P and Q) or R
F	F	F	F	F
F	F	T	F	T
F	T	F	F	F
F	T	T	F	T
T	F	F	F	F
T	F	T	F	T
T	T	F	T	T
T	T	T	T	T

e) (P or R) and (Q or R)
P	Q	R	P or R	Q or R	(P or R) and (Q or R)
F	F	F	F	F	F
F	F	T	T	T	T
F	T	F	F	T	F
F	T	T	T	T	T
T	F	F	T	F	F
T	F	T	T	T	T
T	T	F	T	T	T
T	T	T	T	T	T


Chapter 8 Discussion Problem #3
a) Sum = n(n+1)/2
ex: if n = 5,
1 + 2 + 3 + 4 + 5 = 5(6)/2 = 15

c) sum = 0
num = int(input("Enter a number (999 to stop): "))
while num != 999:
    sum += num
    num = int(input("Enter a number (999 to stop): "))
print("Sum =", sum)



Chapter 8 Programming Exercise #1
n = int(input("Enter which Fibonacci number to display: "))

if n <= 0:
    print("Please enter a positive integer.")
elif n == 1:
    print("The 1st Fibonacci number is 1")
elif n == 2:
    print("The 2nd Fibonacci number is 1")
else:
    
    first = 1
    second = 1
   
    for i in range(3, n + 1):
        next_num = first + second
        first = second
        second = next_num

    print(f"The {n}th Fibonacci number is {second}")



Chapter 8 Programming Exercise #4
x = int(input("Enter a natural number: "))

if x <= 0:
    print("Please enter a positive integer.")
else:
    print("Syracuse sequence:")
    print(x, end=" ")

    while x != 1:
        if x % 2 == 0:      # x is even
            x = x // 2
        else:               # x is odd
            x = 3 * x + 1
        print(x, end=" ")

    print("\nSequence complete.")

    




