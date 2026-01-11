# dict
# function 
# sting 
# numpy 
# pandas
import pandas as pd
df = pd.read_csv('data.csv')
male = df[(df['Sex']=='male') & (df['Survived']==1) & (df['Age']>=20)]['Pclass'].value_counts().to_dict()
female = df[(df['Sex']=='female') & (df['Survived']==1) & (df['Age']>=20)]['Pclass'].value_counts().to_dict()
x = df['Pclass'].unique()
for i in sorted(x):
    print(f'Pclass:{i}')
    print(f'  male:{male[i]}')
    print(f'  female:{female[i]}')