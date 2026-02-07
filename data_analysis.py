import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")
print("First 5 rows of dataset:")
print(df.head())
print("\nDataset Info:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

# Corrected: Using 'Marks' as a valid column name
column_name = 'Marks'
average_value = df[column_name].mean()
print(f"\nAverage of {column_name}: {average_value}")

plt.figure()
# Corrected: Using 'Age' as category and 'Marks' as numeric column
df.groupby('Age')['Marks'].mean().plot(kind='bar')
plt.title('Average Marks by Age Group')
plt.xlabel('Age')
plt.ylabel('Average Marks')
plt.show()

plt.figure()
# Corrected: Using 'StudyHours' and 'Marks' for scatter plot
plt.scatter(df['StudyHours'], df['Marks'])
plt.title('Scatter Plot of Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.show()

plt.figure()
correlation = df.corr(numeric_only=True)
plt.imshow(correlation)
plt.colorbar()
plt.title('Correlation Heatmap')
plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=90)
plt.yticks(range(len(correlation.columns)), correlation.columns)
plt.show()