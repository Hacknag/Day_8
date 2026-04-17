alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

def encrypt(original_text, shift_amount):
    result = ""
    for i in range(len(original_text)):
        # print("aca empieza primer loop")
        for letter in range(len(alphabet)):
            # print("aca empieza segundo loop")
            if alphabet[letter] == original_text[i]:
                # print(alphabet[(letter+shift_amount)%26])
                shifted_letter = alphabet[(letter + shift_amount)%26]
                result = result + shifted_letter
                # print(str(alphabet[letter]) + " this is the one from the alphabeth")
                # print(str(original_text[i]) + " this is the one from the original text")
    print(result)

def decrypt(original_text, shift_amount):
    result = ""
    for i in range(len(original_text)):
        # print("aca empieza primer loop")
        for letter in range(len(alphabet)):
            # print("aca empieza segundo loop")
            if alphabet[letter] == original_text[i]:
                # print(alphabet[(letter+shift_amount)%26])
                shifted_letter = alphabet[(letter - shift_amount)%26]
                result = result + shifted_letter
                # print(str(alphabet[letter]) + " this is the one from the alphabeth")
                # print(str(original_text[i]) + " this is the one from the original text")
    print(result)

if direction != "encode" and direction != "decode":
    print("Please enter a valid direction")
elif direction == "encode":
    encrypt(original_text= text, shift_amount= shift)
elif direction == "decode":
    decrypt(original_text= text, shift_amount= shift)

# encrypt("aca", 29)

# TODO-4: What happens if you try to shift z forwards by 9? Can you fix the code?

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

