from PIL import Image

# Function to encrypt the image
def encrypt_image(input_path, output_path, key):

    image = Image.open(input_path).convert("RGB")

    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            # Apply XOR operation
            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    image.save(output_path)

    print("Image encrypted successfully!")


# Function to decrypt the image
def decrypt_image(input_path, output_path, key):

    image = Image.open(input_path).convert("RGB")

    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            # Apply XOR operation again
            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    image.save(output_path)

    print("Image decrypted successfully!")


# Main program
print("===== IMAGE ENCRYPTION TOOL =====")

print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice: ")

key = int(input("Enter encryption key (1-255): "))

if key < 1 or key > 255:
    print("Invalid key! Enter a number between 1 and 255.")

elif choice == "1":

    input_path = input("Enter original image path: ")
    output_path = input("Enter encrypted image name: ")

    encrypt_image(input_path, output_path, key)

elif choice == "2":

    input_path = input("Enter encrypted image path: ")
    output_path = input("Enter decrypted image name: ")

    decrypt_image(input_path, output_path, key)

else:
    print("Invalid choice!")