# ตัวอย่าง input list
input_list = ['a', 'b', 'a', 'c', 'c', 'a', 'd', 'e', 'f', 'f', 'b', 'g']

# Sorting the list to get the characters in order
input_list_sorted = sorted(input_list)

# Initializing a result list to store the counted characters
result = []

# Nested loop to count occurrences
for i in range(len(input_list_sorted)):
    count = 1  # Start with 1 occurrence
    # Count occurrences of input_list_sorted[i]
    for j in range(i + 1, len(input_list_sorted)):
        if input_list_sorted[i] == input_list_sorted[j]:
            count += 1
        else:
            break
    # If the character hasn't been added to the result list, add it
    if input_list_sorted[i] not in [item[0] for item in result]:
        result.append((input_list_sorted[i], count))

# Print the result in the required format
for char, count in result:
    print(f"{char}={count}", end=" ")  # Print in the required format
