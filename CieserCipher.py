def caesar_cipher(text, shift):    
    result = ""    
    # Keep the shift within the alphabet range (0 to 25)    
    shift = shift % 26    
    for char in text:        
        if char.isupper():            
            # Encrypt uppercase letters            
            new_position = (ord(char) - ord("A") + shift) % 26            
            result += chr(new_position + ord("A"))        
        elif char.islower():            
           
            # Encrypt lowercase letters            
            new_position = (ord(char) - ord("a") + shift) % 26            
            result += chr(new_position + ord("a"))        
        else:            
       
        # Keep spaces, numbers and special characters unchanged            
            result += char    
    return result
   
print("===== CAESAR CIPHER PROGRAM =====")
print("1. Encrypt a message")
print("2. Decrypt a message")
choice = input("Enter your choice (1 or 2): ")
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))
   
if choice == "1":    
        output = caesar_cipher(message, shift)    
        print("Encrypted message:", output)
       
elif choice == "2":      
    # Decryption reverses the shift    
        output = caesar_cipher(message, -shift)    
        print("Decrypted message:", output)
       
else:    
        print("Invalid choice. Please select 1 or 2.")