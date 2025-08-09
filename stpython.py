class EmptyStackError(Exception):
      pass
class stackpy:
          def __init__(self):
              self.items = []
          

          def is_empty(self):
              return self.items==[]
          
          def size(self):
                      return len(self.items)
          
          def push(self, item):
              self.items.append(item)                                                     

          def pop(self):                          
           if self.is_empty():
                 raise EmptyStackError("Stack is Empty")
           return self.items.pop
          
          def peek(self):
              if self.is_empty():
                  raise EmptyStackError("Stack is Empty")
              return self.items[len(self.items)-1]
          
          def display(self):
             print(self.items)
          
##############################################

if __name__ == "__main__":
    st = stackpy()

    while True:     
          print("1. Push")
          print("2. Pop")
          print("3. Peek")
          print("4. Display")
          print("5. Size")
          print("6. Exit")
          
          choice = int(input("Enter your choice: "))
          
          if choice == 1:
              x=int(input("Enter the item to push: "))
              st.push(x)

          elif choice == 2: 
                    x= st.pop()
                    print("popped element is ", x)

          elif choice == 3:
                    x = st.peek()
                    print("Peeked element is ", x)

          elif choice == 4:
                print("Size of stack is ", st.size())

          elif choice == 5:
                   x=st.display()

          elif choice == 6:
                   print("Exiting...")
                   break
          else:
                   print("Invalid choice, please try again.")
          print()
