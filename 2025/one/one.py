with open('input', 'r') as file:
    content = file.read()

# print(content)

head=50
count=0
print(0,0,"\t",head)

for line in content.splitlines():
    dir =line[0]
    val = int(line[1:])
    if dir=='R':
        head += val
    elif dir=='L':
        head -= val
    head = head % 100
    if head == 0:
        count += 1
    print(dir,val,"\t",head)

print("Count:",count)