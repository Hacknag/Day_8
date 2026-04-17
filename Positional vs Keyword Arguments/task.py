# # Functions with input
#
# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
#
# greet_with_name("Jack Bauer")
#



def calculate_love_score(name1, name2):
    fullNames = name1.upper()+name2.upper()
    true = ["T","R","U","E","L","O","V","E"]
    T = 0
    R = 0
    U = 0
    E = 0
    L = 0
    O = 0
    V = 0
    E2 = 0
    true_list_numbers = [T, R, U, E, L, O, V, E2]

    for i in range(len(fullNames)):
        # print("Inicia primer for again")
        # print(fullNames[i] + "  position:" + str(i))
        for letter in range(len(true)):
            # print("Inicia segundo")
            # print(true[letter] + "  position:" + str(letter))
            if true[letter]  == fullNames[i]:
                # print(str(true_list_numbers[letter]) + " This is the letter E before suma")
                true_list_numbers[letter] = true_list_numbers[letter] + 1
                # print("There is a match! YEY This is the letter ")
                # print(true_list_numbers[letter])
    print(true_list_numbers[7])
    n = 4
    first_slice = true_list_numbers[:n]
    second_slice = true_list_numbers[n:]
    print(true_list_numbers)
    print(first_slice)
    print(second_slice)

    for i in range(len(first_slice)):
        print()


calculate_love_score("uue", "Ae")