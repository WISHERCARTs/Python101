import pandas as pd

data = {
    "Student": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
    "Score": [85, 92, 88, 75, 60, 95],
    "Grade": ["B", "A", "B+", "C", "D", "A+"],
    "Passed": [True, True, True, False, False, True]
}

df = pd.DataFrame(data)

passed = df[df['Passed']==True].sort_values(by=['Score'],ascending=False)

print(passed)

cc = len(list(data.values())[0])

cat = []
for i in range(cc):
    if data['Score'][i] > 90:
        cat.append('High')
    elif 90 >= data['Score'][i] >70:
        cat.append('Medium')
    else:
        cat.append('Low')
data['Category'] = cat

df = pd.DataFrame(data)
print('\n')
print(df)