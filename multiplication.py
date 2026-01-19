import sys
def multiplication(num):
    return (num * i for i in range(1,11))

if __name__ == "__main__":
    try:
        num=int(sys.argv[1])
    except IndexError:
        num=int(input("Enter num:"))
        
    except ValueError:
        print("Please enter valid integer")
        sys.exit(1)
        
    for i in multiplication(num):
        print(i)
 
    
    
       
   