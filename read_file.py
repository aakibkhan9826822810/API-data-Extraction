import json
import pandas as p
with open(r'E:\usabilla\API Data\dummy_data_2026-04-14.json','r') as f:
    result = json.load(f)


df2 = p.json_normalize(result[0]['data'])
df=p.DataFrame(result[0]["data"])
# print(f'Without N\n{df.columns}')
# print(f'With N\n{df2.columns}')

print(df2.head(1).T)
