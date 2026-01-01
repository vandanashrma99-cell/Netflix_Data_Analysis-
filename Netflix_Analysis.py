
# Importing necessary libraries
import pandas as pd  # For data manipulation
import numpy as np  # For numerical operations
import matplotlib.pyplot as plt  # For plotting graphs

# Loading the Netflix dataset
df = pd.read_csv("c:\\netflix_titles.csv")

# Displaying first few rows to understand the dataset
print(df.head())  

# Checking dataset info: data types, non-null counts
print(df.info())  

# Count of Movies vs TV Shows
print(df['type'].value_counts())  

# Top 10 countries with most content
print(df["country"].value_counts().head(10))  

# Count of releases by year
print(df['release_year'].value_counts())  

# Statistical summary for all columns
print(df.describe(include="all"))  

# Checking missing values in all columns
print(df.isna().sum())  # Missing values

# Inspect rows where country is missing
print(df[df['country'].isna()])  

# Fill missing 'country' with 'unknown'
df['country'] = df['country'].fillna('unknown')  
print(df['country'])  

# Fill missing 'cast' with 'Not Available'
df['cast'] = df['cast'].fillna('Not Available')  
print(df['cast'])  

# Display dataset columns
print(df.columns)  

# Check missing values again
print(df.isnull().sum())  

# Inspect 'rating' column
print(df['rating'])  

# Check which rows have missing ratings
print(df['rating'].isnull()[df['rating'].isnull() == True])  

# Data type of 'rating'
print(df['rating'].dtype)  

# Fill missing 'rating' with mode (most common value)
df['rating'].fillna(df['rating'].mode()[0], inplace=True)  
print(df.isnull().sum())  
print(df['rating'].isnull().sum())  

# Fill missing 'director' with 'Unknown'
df['director'].fillna("Unknown", inplace=True)  

# Drop rows where 'date_added' is missing
df.dropna(subset=['date_added'], inplace=True)  
print(df['date_added'].isnull().sum())  

# Fill missing 'duration' with 'unknown'
df['duration'].fillna('unknown', inplace=True)  
print("Missing in duration:", df['duration'].isnull().sum())  

# Check Movie vs TV Shows again
print("Movie VS TV Shows:")
print(df['type'].value_counts())  

# Count of Movies and TV Shows dynamically
total = df['type'].value_counts()

# Calculate percentages
movies_percent = (total.get('Movie', 0) / total.sum()) * 100
show_percent = (total.get('TV Show', 0) / total.sum()) * 100

# Print neatly
print("Movies: {:.2f}%".format(movies_percent))
print("TV Shows: {:.2f}%".format(show_percent))

# Top 10 countries with most content
print("Top 10 countries with most content:")
print(df['country'].value_counts().head(10))  

# Top 10 genres
print("Top 10 Genres: ")
gernes = df['listed_in'].str.split(',')
all_gernes = gernes.explode()  # Split multiple genres and flatten
print(all_gernes.value_counts().head(10))  

# Convert release_year to int
df['release_year'] = df['release_year'].astype(int)  
print(df['release_year'])  

# Recent 10 years content growth
yearly_counts = df['release_year'].value_counts().sort_index().tail(10)  
plt.figure(figsize=(12,5))
plt.bar(yearly_counts.index, yearly_counts.values)
plt.title("Year-wise Netflix content")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.show()

# Top 10 countries by number of Netflix titles
country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(10,5))
plt.plot(country_counts.index, country_counts.values, marker='o', color='green')
plt.title("Top 10 Countries by Netflix Titles")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# Movies vs TV Shows by year
type_year = df.groupby(['release_year','type']).size().unstack().fillna(0)
type_year_last10 = type_year.tail(10)

# Bar plot for Movies vs TV Shows in last 10 years
type_year_last10.plot(kind='bar', figsize=(12,6))
plt.title("Movies vs TV Shows in last 10 years on Netflix")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.show()

# Line plot for growth of Movies vs TV Shows in last 10 years
plt.figure(figsize=(12,6))
plt.plot(type_year_last10.index, type_year_last10['Movie'], marker='o', label='Movies')
plt.plot(type_year_last10.index, type_year_last10['TV Show'], marker='o', label='TV Shows')
plt.title("Movies vs TV Shows Growth Over Last 10 Years")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
plt.grid(True)
plt.legend()
plt.show()


