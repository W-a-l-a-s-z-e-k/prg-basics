with open("pets.txt", 'r') as file:
    content = file.read()

print(content)
lines = content.split()
print("liczba slow:", len(lines))