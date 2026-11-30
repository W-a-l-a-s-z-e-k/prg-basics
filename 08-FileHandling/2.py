def read_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content
# funkcja odczytuje plik

file_cont = read_file("car_park.txt")
file_lines = file_cont.splitlines()

total = 0
for line in file_lines:
    total += int(line)
    # sumowanie liczb w kazdej linijce

print("total cars parked:", total)

#program oblicza sume samochodow