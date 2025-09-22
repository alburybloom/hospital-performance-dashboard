import pandas as pd, numpy as np, os
os.makedirs('data/synthetic', exist_ok=True)
np.random.seed(42)
states = ['MD','PA','VA','DC','DE','NJ','NY','NC','MA','FL']
n=500
df = pd.DataFrame({
    'hospital_id': range(100000,100000+n),
    'hospital_name': [f'Hospital {i}' for i in range(n)],
    'state': np.random.choice(states, size=n),
    'rating': np.random.randint(1,6,size=n),
    'meets_quality': np.random.choice([0,1], size=n, p=[0.35,0.65]),
    'date': pd.date_range('2022-01-01', periods=n, freq='7D')
})
df.to_csv('data/synthetic/cleaned_hospital_data.csv', index=False)
print('Wrote data/synthetic/cleaned_hospital_data.csv')