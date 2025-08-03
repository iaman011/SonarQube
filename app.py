def add (x,y):
    return x+y

def subtract(x,y):
    return x-y

def max_of_two(a,b):
    if a>b:
        return a
    else:
        return b
    
if __name__ == "main":   # it is entry point Similar to int main in C++
    print("Addition: ", add(2,3))
    print("Subtraction: ", subtract(2,3))
    print("max_of_two: ", max_of_two(2,3))