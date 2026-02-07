def safe_file_opener():
   
    filename = input("Enter a filename (e.g., config.txt): ")
    
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("File content:\n", content)
    except FileNotFoundError:
    
        print("Oops! That file doesn't exist yet.")

safe_file_opener()