#!/usr/bin/env python
# coding: utf-8

# A reail superstore wants to understand its sales performance across regions, categories, and customers to identify growth opportunities and reduce losses

# which regions and product categories are performing best?
# where are the losses occurring?
# what are key insights into sales trends,profits, and customers?

# In[127]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# load dataset
df=pd.read_csv('US Superstore data.xls - Orders.csv')


# In[128]:


df.head()


# In[129]:


# data understanding
df.info()


# In[130]:


df.shape


# In[131]:


df.describe()


# In[132]:


df.describe(include='all')


# DATA CLEANING
# 

# In[133]:


df.isnull().sum()


# In[134]:


df.dropna(inplace=True)


# In[135]:


df.duplicated().sum()


# In[136]:


df.drop_duplicates(inplace=True)


# In[137]:


df['Order Date']=pd.to_datetime(df['Order Date'])


# In[138]:


df['Ship Date']=pd.to_datetime(df['Ship Date'])


# In[139]:


df.info()


# In[140]:


df.info()


# EXPLORATORY DATA ANALYSIS(EDA)

# In[141]:


print(df['Category'].unique())


# In[142]:


print(df['Sub-Category'].unique())


# In[143]:


print(df['Region'].value_counts())


# In[144]:


print(df['Segment'].value_counts())


# In[145]:


sns.histplot(df['Sales'],bins=5,color='green')
plt.title('Distribution of sales')
plt.show()


# In[146]:


sns.histplot(df[df['Sales']<5000]['Sales'],bins=30,color='green')
plt.title('Distribution of sales')
plt.show()


# In[147]:


sns.histplot(df[df['Sales']<5000]['Sales'],bins=30,kde=True,color='green')
plt.xscale('log')
plt.title('Distribution of sales (Log Scale)')
plt.xlabel('Sales (log scale)')
plt.show()


# In[148]:


sns.boxplot(x=df['Sales'])
plt.title('boxplot of sales')
plt.show()


# In[149]:


sns.boxplot(x=np.log1p(df['Sales']))
plt.title('boxplot of log(Sales)')
plt.xlabel('log of Sales')
plt.show()


# In[150]:


sns.boxplot(x=df['Sales'])
plt.xlim(0,5000)
plt.title('boxplot of sales(0-5000 only)')
plt.xlabel('log of Sales')
plt.show()


# In[151]:


q1=df['Sales'].quantile(0.25)
q3=df['Sales'].quantile(0.75)
IQR=q3-q1


# In[152]:


upper_limit=q3+1.5*IQR


# In[153]:


Outlier=df[df['Sales']>upper_limit]


# In[154]:


print(len(Outlier))


# In[155]:


sns.boxplot(data=df,x='Segment',y='Sales')
plt.title('Box plot of sales by segment')
plt.show()


# In[ ]:





# In[156]:


sns.barplot(data=df,x='Category',y='Profit',estimator=sum,palette='viridis')
plt.title('Total Profit by Category')
plt.show()


# In[157]:


sns.scatterplot(data=df,x='Sales',y='Profit',hue='Category')
plt.title('Relationship between Sales and Profit')
plt.show()


# In[158]:


sns.barplot(data=df,x='Region',y='Profit',estimator=sum,palette='viridis')
plt.title('Total Profit by Region')
plt.show()


# In[159]:


sns.barplot(data=df,x='Segment',y='Sales',hue='Region',estimator=sum)
plt.title('Sales by segment across regions')
plt.show()


# In[160]:


df['year']=df['Order Date'].dt.year
df['Month']=df['Order Date'].dt.month_name()


# In[161]:


df.head()


# In[162]:


sales_trend=df.groupby('year')['Sales'].sum().reset_index()


# In[163]:


print(sales_trend)


# In[164]:


sns.lineplot(data=sales_trend,x='year',y='Sales',marker='o')
plt.title('Yearly sales Trend')
plt.show()


# In[165]:


df['yearMonth']=df['Order Date'].dt.to_period('M').astype(str)


# In[166]:


df.head()


# In[167]:


monthly_sales=df.groupby('yearMonth')['Sales'].sum().reset_index()


# In[168]:


plt.figure(figsize=(12,6))
sns.lineplot(data=monthly_sales,x='yearMonth',y='Sales',marker='o')
plt.title('Montly Sales Trend')
plt.xlabel('month')
plt.ylabel('Total sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# In[169]:


monthly_year=df.groupby(['year','Month'])['Sales'].sum().reset_index()


# In[170]:



monthly_year.head()


# In[171]:


from calendar import month_name
month_order=list(month_name[1:])


# In[172]:


month_order


# In[173]:


monthly_year['Month']=pd.Categorical(monthly_year['Month'],categories=month_order,ordered=True)


# In[174]:


monthly_year['Month'].head(10)


# In[175]:


monthly_year=monthly_year.sort_values(['year','Month'])


# In[176]:


monthly_year['Month'] = monthly_year['Month'].astype(str)


# In[177]:


plt.figure(figsize=(12,6))
sns.lineplot(data=monthly_year,x='Month',y='Sales',hue='year',marker='o')
plt.title('Monthly Sales Trend by year')
plt.xticks(rotation=45)
plt.show()


# In[178]:


top_sub=df.groupby('Sub-Category')['Profit'].sum().sort_values(ascending=False).head(10)


# In[179]:


top_sub.plot(kind='bar',color='teal',title='Top 10 subcategories by profit')
plt.show()


# In[180]:


low_sub=df.groupby('Sub-Category')['Profit'].sum().sort_values(ascending=True).head(5)


# In[181]:


low_sub.plot(kind='bar',color='yellow',title='low 5 subcategories by profit')
plt.show()


# In[182]:


sns.scatterplot(data=df,x='Discount',y='Profit',hue='Category')
plt.title('Impact of Discount on profit')
plt.show()


# In[183]:


corr=df[['Sales','Profit','Discount','Quantity']].corr()
sns.heatmap(corr,cmap='coolwarm')
plt.title('Correlation matrix')
plt.show()


# In[ ]:




