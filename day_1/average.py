

try:
 firstSubject = float(input("Enter the marks of nepali:\t"))
 secondSubject = float(input("Enter the marks of english:\t"))
 thirdSubject = float(input("Enter the marks of science:\t"))
 fourthSubject = float(input("Enter the marks of math:\t"))
 fifthSubject = float(input("Enter the marks of java advance:\t"))
except: ValueError("Pls enter the marks in numeric value.")

avg =(fifthSubject+secondSubject+thirdSubject+fourthSubject+fifthSubject)/5


print(f"The average marks is {avg}.")