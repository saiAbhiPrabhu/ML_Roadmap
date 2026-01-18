import numpy as np

array = np.array([[1,2,3,4],
                  [5,6,7,8],
                  [9,10,11,12],
                  [13,14,15,16]])

print(array[::-1,::-1])

import pandas as pd

data = {
    "Name": ["Alexa", "Matthew", "Sai"],
    "Age": [49, 53, 19]
}

df = pd.DataFrame(data, index=["Person 1", "Person 2", "Person 3"])

new_rows = pd.DataFrame({"Name": ["Stuart", "Billy"], "Age": [13, 20]}, index=["Person 4", "Person 5"])

new_df = pd.concat([df, new_rows])

print(new_df)