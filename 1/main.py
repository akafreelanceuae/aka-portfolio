#find charachters present in str1 but not in str2
while True:
    print("\n====== Find charachters present in first string but missing in ssecond =====\n")
    
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    
    missing = sorted(set(s1) - set(s2))
    
    if missing:
        print("The letters are:")
        for char in missing:
            print(char)
    else:
        print("All letters from the first string are present in the second string.")
        
    opt = input("\nDo you want to continue (y/n): ").strip().lower()
    
    if opt == 'n':
        print("Exiting the program.")
        break
    elif opt != 'y':
        print("Invalid input. Exiting the program.")
        break
        
        