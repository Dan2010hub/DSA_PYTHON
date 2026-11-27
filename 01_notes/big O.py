
my_friends_list = ["Nelson", "Daniel", "John"]

def greet_friends_list(friends_list):
    print("---- FIRST TEST-----")
    for name in friends_list:  # BIG O law: O(n)
        print("Hello", name)


def handshake_pairs(friends_list):
    print("---- SECOND TEST -----")
    for name1 in friends_list: # outerloop 
        for name2 in friends_list: # inner loop (nested) =O (n^2)
            print(name1, "shake hands with ", name2)

greet_friends_list(my_friends_list)
handshake_pairs(my_friends_list)
