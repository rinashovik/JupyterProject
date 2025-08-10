from AwesomeRobot import make_Tea

make_Tea()

fruits = ["apple", "banana", "orange", "papaya", "kiwi", "jack fruits"]
userInput = input("Please enter your fruits name: ").lower()

if userInput in fruits:
    print("Fruits is available.")
else:
    print("Fruits is unavailable.")


    print("\n***************\n")
    #Frequency of word

    # dictionary
inputs = input("Please enter the sentence: ").lower()

words = inputs.split()
print(f"you entered the sentence : {words}")
print(type(words))
#print(type(words))


count_words = {}

for word in words:
    # print(word)
    if word in count_words:
            count_words[word] += 1
    else:
            count_words[word] =1

#print(f"{word} : {count_words.items()}")

for word, n in count_words.items():
    print(f"{word}: {n}")



