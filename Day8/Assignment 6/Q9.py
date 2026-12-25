# Q9.Create a class Counter with a value starting at 0.
# Add methods to:
# increment
# decrement
# display value

class Counter:
    def __init__(self):
        self.Value=0
        print("Initial value : 0")


    def increment(self):
        self.Value=self.Value+1
        print(f"After Increment : {self.Value}")

    def decrement(self):
        self.Value=self.Value-1
        print(f"After Decrement : {self.Value}")

    def display(self):
        print(f"Final value : {self.Value}")

a1=Counter()
a1.increment()
a1.display()
a1.decrement()
a1.display()