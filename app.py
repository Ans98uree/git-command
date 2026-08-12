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

'''
git --version >> to check the current version of the git installed
git config --list >> to get the configuration list in git
git status >> to check the status of directory(folder) using git
git init >> initialize the git into the current working directory
git add . >> add all the untracked files from the directory to the staging area

staging area >> refer to the point where the files are ready to push into git(for each changes)
git add.app.py >> add only the app.py into the staging area
git commit -m "message" >> commit the current change (version) into the git reprosity
commit >> a snapshot of your project at a particular point
git log >> the entire history and list of all commits from the directory
git branch >> list all the branches from the list
git branch development >> create new branch named development


'''