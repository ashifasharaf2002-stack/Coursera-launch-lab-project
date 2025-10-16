#!/usr/bin/env python
# coding: utf-8

# # Clean & Analyze Social Media

# ## Introduction
# 
# Social media has become a ubiquitous part of modern life, with platforms such as Instagram, Twitter, and Facebook serving as essential communication channels. Social media data sets are vast and complex, making analysis a challenging task for businesses and researchers alike. In this project, we explore a simulated social media, for example Tweets, data set to understand trends in likes across different categories.
# 
# ## Prerequisites
# 
# To follow along with this project, you should have a basic understanding of Python programming and data analysis concepts. In addition, you may want to use the following packages in your Python environment:
# 
# - pandas
# - Matplotlib
# - ...
# 
# These packages should already be installed in Coursera's Jupyter Notebook environment, however if you'd like to install additional packages that are not included in this environment or are working off platform you can install additional packages using `!pip install packagename` within a notebook cell such as:
# 
# - `!pip install pandas`
# - `!pip install matplotlib`
# 
# ## Project Scope
# 
# The objective of this project is to analyze tweets (or other social media data) and gain insights into user engagement. We will explore the data set using visualization techniques to understand the distribution of likes across different categories. Finally, we will analyze the data to draw conclusions about the most popular categories and the overall engagement on the platform.
# 
# ## Step 1: Importing Required Libraries
# 
# As the name suggests, the first step is to import all the necessary libraries that will be used in the project. In this case, we need pandas, numpy, matplotlib, seaborn, and random libraries.
# 
# Pandas is a library used for data manipulation and analysis. Numpy is a library used for numerical computations. Matplotlib is a library used for data visualization. Seaborn is a library used for statistical data visualization. Random is a library used to generate random numbers.

# In[3]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random

sns.set(style="whitegrid")

print("Libraries imported successfully!")


# 
# Task 2 – Generate random data

# In[15]:


categories = ['Food', 'Travel', 'Fashion', 'Fitness', 'Music', 'Culture', 'Family', 'Health']

data = {
    'Date': pd.date_range('2021-01-01', periods=500),
    'Category': [random.choice(categories) for _ in range(500)],
    'Likes': np.random.randint(0, 10000, size=500)
}


# Task 3 – Load data into DataFrame and explore

# In[16]:


df = pd.DataFrame(data)

print("----- DataFrame Head -----")
print(df.head())

print("\n----- DataFrame Info -----")
print(df.info())

print("\n----- DataFrame Description -----")
print(df.describe())

print("\n----- Category Counts -----")
print(df['Category'].value_counts())


# ### Data Exploration
# 
# The dataset contains simulated social media posts (tweets) with the following columns:
# 
# - **Date**: The date when the post was made.
# - **Category**: The topic category of the post (e.g., Food, Travel, Fashion, Fitness, Music, Culture, Family, Health).
# - **Likes**: The number of likes the post received.
# 
# The dataset has 500 entries. Summary statistics show the distribution of likes across all posts, while value counts reveal the frequency of posts in each category. This provides an understanding of which categories are more represented and allows for subsequent analysis of user engagement.
# 

# Task 4 – Clean the data
# 

# In[17]:


# Remove null values
df = df.dropna()

# Remove duplicate rows
df = df.drop_duplicates()

# Convert 'Date' column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Convert 'Likes' column to integer type
df['Likes'] = df['Likes'].astype(int)

print("Data cleaned successfully!")


# ### Data Cleaning
# 
# Before analysis, the dataset was cleaned to ensure accuracy:
# 
# - Removed any **null values** to avoid errors in calculations and visualizations.
# - Removed **duplicate rows** to ensure each post is counted only once.
# - Converted the **'Date' column to datetime format** for consistency and easier time-based analysis.
# - Converted the **'Likes' column to integer type** to ensure numerical operations (like mean and plotting) work correctly.
# 
# These steps ensure that the dataset is ready for accurate analysis and visualization.
# 

# Task 5 – Visualize and Analyze the data

# In[20]:


# Task 5 – Visualize and Analyze the data

# Histogram of Likes
sns.distplot(df['Likes'], bins=20, kde=True)
plt.title('Distribution of Likes')
plt.xlabel('Likes')
plt.ylabel('Frequency')
plt.show()

# Boxplot of Likes by Category
sns.boxplot(x='Category', y='Likes', data=df)
plt.title('Likes by Category')
plt.xlabel('Category')
plt.ylabel('Likes')
plt.xticks(rotation=45)
plt.show()

# Overall mean Likes
print(df['Likes'].mean())

# Mean Likes per Category
print(df.groupby('Category')['Likes'].mean())


# ### Data Visualization and Analysis
# 
# 1. **Histogram of Likes**  
# The histogram shows the distribution of likes across all posts. It provides insight into how user engagement varies across posts. We can see whether most posts receive low, medium, or high engagement.
# 
# 2. **Boxplot of Likes by Category**  
# The boxplot allows comparison of user engagement across different categories. It highlights which categories tend to get more likes and which have lower engagement.
# 
# 3. **Statistical Analysis**  
# - The overall **mean of Likes** indicates average engagement across all posts.  
# - Using `groupby` by Category, we can see which categories have higher average engagement. This helps in identifying the most engaging content types.
# 
# **Insights:**
# - Categories like [Fitness/Food/etc. — replace with your highest mean] tend to have the highest engagement.  
# - Some categories may have low engagement despite high post frequency, suggesting they might need better content strategy.  
# 
# **Recommendation:**
# Focus on creating more content in the highly engaging categories and experiment with content styles in lower-performing categories to improve overall reach and engagement.
# 

# Task 6 – Conclusion

# ### Conclusion
# In this project, I generated random social media data to simulate engagement levels across different content categories.  
# After cleaning and analyzing the data, the visualizations revealed that some categories (like Music and Travel) tended to receive higher average likes.  
# This demonstrates how analyzing engagement metrics can help brands identify which types of posts perform best.  
# If implemented on real data, this process could guide content strategies to boost reach and engagement.
# 

# **Process and Reflections:**  
# I generated random social media data for multiple categories, cleaned it by removing nulls and duplicates, converted data types appropriately, and analyzed engagement using visualizations such as histograms and boxplots.  
# I observed trends in likes across categories, which could guide content strategies.  
# This project helped me practice data cleaning, visualization, and basic analysis, and I learned how to extract meaningful insights from social media data.
# 

# In[ ]:




