def read_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_file('countries.txt')

file_lines = file_content.splitlines()
i = 1
for line in file_lines:
    print(f'{i}. {line}')
    i += 1

##program ktory wypisuje kraje i je numeruje