'''Problem 1'''
def count_lines_with_word(filename, word):
    count = 0
    try:
        with open(filename, 'r') as f:
            for line in f:
                if word.lower() in line.lower():
                    count += 1
        return count
    except FileNotFoundError:
        return 0
with open("sample.txt", "w") as f:
    f.write("Hello world\n")
    f.write("Python is fun\n")
    f.write("HELLO again\n")
    f.write("nothing here\n")

print(count_lines_with_word("sample.txt", "hello")) 
print(count_lines_with_word("sample.txt", "Python"))  
print(count_lines_with_word("missing.txt", "hello"))  


'''Problem 3'''
def safe_calculate(num1, num2, operation):
    
    try:
        # floats
        a = float(num1)
        b = float(num2)

        if operation == '+':
            return a + b
        elif operation == '-':
            return a - b
        elif operation == '*':
            return a * b
        elif operation == '/':
            if b == 0:
                return "Error: Division by zero"
            return a / b
        else:
            return "Error: Invalid operation"

    except ValueError:
        return "Error: Invalid number"
    #test
print(safe_calculate(10, 5, '+'))      
print(safe_calculate("10", "5", '-'))   
print(safe_calculate(10, 0, '/'))      
print(safe_calculate("abc", 5, '+'))   
print(safe_calculate(10, 5, '%'))      

'''Problem 4'''
def is_palindrome_recursive(s):

    cleaned = "".join(ch.lower() for ch in s if ch != " ")

    if len(cleaned) <= 1:
        return True

    if cleaned[0] != cleaned[-1]:
        return False

    return is_palindrome_recursive(cleaned[1:-1])
#test

print(is_palindrome_recursive("racecar"))  
print(is_palindrome_recursive("hello"))                      
print(is_palindrome_recursive("A man a plan a canal Panama")) 
print(is_palindrome_recursive(""))                            
print(is_palindrome_recursive("a"))       

