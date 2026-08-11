# git status
# git init 
# prime or not


number = int(input("Enter the number: "))

while number < 1:

    number = int(input("Enter the number again"))

for i in range(2,number):

    if number % i == 0:

        print("Not prime")

        break

else:

    print("Prime")

# armstrong or not

