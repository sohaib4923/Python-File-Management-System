import os

def create_file(filename):
    try:
        with open(filename,'x') as f:
            print(f"File name : {filename}: Created successfully!")
    except FileExistsError:
        print(f"Entered File {filename} Already exists!")
    except Exception as E :
            print("An Error occurred!")


def view_all_files():
    files = os.listdir()
    if not files:
         print("No file found!")
    else:
         print("Files in directory!") 
         for file in files:
              print(file)    



def delete_file(filename):
    try:
          os.remove(filename)
          print(f"{filename} has been deleted successfully!")
    except FileNotFoundError:
         print("File Not Found")
    except Exception as E:
         print("An error occurred!")  
     

def read_file(filename):
     try:
          with open(filename,"r") as f:
           content=f.read()
           print(f"Content of {filename} : \n {content}") 
     except FileNotFoundError:
          print(f"{filename} doesn't exist!")

     except Exception as e:
          print("An error ocurred!")     

def edit_file(filename):
     try:
        with open(filename,"a") as f:
            content=input("Enter a data to add :")
            f.write(content)
            print(f"Content Successfully Added in {filename}")
     except FileNotFoundError:
        print(f"{filename} doesn't exist!")
     except Exception as E:
        print("An error occurred!")     


def main():
    while True:
        print("==========FILE MANAGEMENT==========")
        print("1: Create a File")
        print("2: View all File")
        print("3: Delete File")
        print("4: Read File")
        print("5: Edit File")
        print("6: Exit")
        print("==========xxxxxxxxxxxxxxx==========") 
        try:
            choice=int(input("Enter your choice(1-6)="))
        except Exception as e:
            print("Error occurred ,try again!")
        if choice==1:
            filename = input("Enter File name to create: ")
            create_file(filename)
        elif choice==2 :
            view_all_files()   
        elif choice==3:
                filename=input("Enter File name you want to delete: ")
                delete_file(filename)
        elif choice ==4:
            filename=input("Enter File name to Read: ")
            read_file(filename)
        elif choice == 5:
            filename=input("Enter File name to Edit: ")
            edit_file(filename)
        elif choice==6:
            print("Thanks to Visit")
            break
        else:
            print("Enter between 1-6,try again!")
            
if __name__=="__main__":
    main()