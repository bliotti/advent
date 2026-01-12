with open('input', 'r') as file:
    content = file.read()

head = 50
count = 0

print(f"Start:\t\thead={head}\t\t\t\t\t\tcount={count}")
print("-" * 80)

for line in content.splitlines():
    dir = line[0]
    val = int(line[1:])
    old_head = head
    old_count = count
    passes = 0
    
    if dir == 'R':
        # Count passes through 0 going right
        passes = (head + val) // 100
        count += passes
        head = (head + val) % 100
        print(f"{dir}{val}:\t\t{old_head} + {val}\t= {old_head + val}\t→ {head}\t\tpasses={passes}\tcount: {old_count} → {count}")
    elif dir == 'L':
        # Count passes through 0 going left
        # We cross 0 if val > head (and head > 0)
        if head > 0 and val >= head:
            # Calculate how many times: once to get to 0, then additional full circles
            passes = 1 + (val - head) // 100
            count += passes
            print(f"{dir}{val}:\t\t{old_head} - {val}\t= {old_head - val}\t→ {(old_head - val) % 100}\t\tpasses={passes}\tcount: {old_count} → {count}\t(crosses 0)")
        elif head == 0 and val > 0:
            # Starting at 0, going left: count full circles only
            passes = val // 100
            count += passes
            print(f"{dir}{val}:\t\t{old_head} - {val}\t= {old_head - val}\t→ {(old_head - val) % 100}\t\tpasses={passes}\tcount: {old_count} → {count}\t(from 0)")
        else:
            print(f"{dir}{val}:\t\t{old_head} - {val}\t= {old_head - val}\t→ {(old_head - val) % 100}\t\tpasses=0\tcount: {old_count} → {count}\t(no cross)")
        head = (head - val) % 100

print("-" * 80)
print(f"\nFinal Count: {count}")