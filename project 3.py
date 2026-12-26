def shutdown():
    a = input("Do you want to shutdown (yes/no): ")
    if a == "yes":
        print("Shutting down...")
    elif a == "no":
        print("abort shutdown")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
shutdown()