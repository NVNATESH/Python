import time
class test:
    def __init__(self):
        print("Object Intialization...")
    def __del__(self):
        print("Fulfilling Last wish..")
t1 = test()
time.sleep(5)
print("End of application")
