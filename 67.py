class employee:
    def __init__(self):
         print("employee Created")

    def __del__(self):
         print("Desturctor called")

def create_obj():
     print("Creating Object")
     obj = employee()
     print("function end.....")
     return obj


print("creating create_obj")
obj = employee()
print("Program Ended")


    


