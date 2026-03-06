# Traffic Violations Insight System

## EDA, Data Cleaning and Interactive Streamlit Dashboard

### Project Overview

This project is about analyzing a large traffic violations dataset and converting raw messy data into meaningful insights using Python, SQL, and Streamlit.
The dataset contains around 10 lakh records, so proper data cleaning, preprocessing, and visualization were required to understand the patterns in traffic violations.

The main aim of this project is to build a complete analytics system that includes data cleaning, exploratory data analysis (EDA), and an interactive dashboard for visualization.

---

### Problem Statement

Traffic departments and safety agencies collect a huge amount of traffic violation data every year.
But this raw data usually contains missing values, duplicates, incorrect formats, and inconsistent labels.
Because of this, it becomes difficult to analyze the data directly.

So in this project, I cleaned the raw dataset, performed EDA, stored the data in SQL, and built a Streamlit dashboard to generate useful insights.

---

### Technologies Used

* Python (Pandas, NumPy)
* PostgreSQL (SQL)
* Streamlit
* Matplotlib and Plotly
* VS Code
* pgAdmin 4

---

### Dataset Information

Dataset Name: Traffic_Violations.csv

The dataset includes details like:

* Date and Time of Stop
* Agency and Location
* Violation Description
* Vehicle Type, Make, Model
* Driver Race and Gender
* Accident, Injury, Alcohol indicators
* Charges and Violation Type

Since the dataset is large and messy, preprocessing was an important step before analysis.

---

### Project Workflow

First, I loaded the raw CSV dataset into Python using Pandas.
Then I performed data cleaning and preprocessing to make the dataset usable.
After cleaning, I conducted Exploratory Data Analysis (EDA) to find patterns and trends.
Next, I stored the cleaned data in PostgreSQL for structured querying.
Finally, I built an interactive dashboard using Streamlit to visualize the insights.

---

### Data Cleaning and Preprocessing

During cleaning, I performed the following steps:

* Removed duplicate records using SeqID
* Converted Date of Stop into datetime format
* Standardized Time format
* Handled missing values (text → "Unknown")
* Converted Yes/No columns into boolean values
* Cleaned latitude and longitude values (replaced 0 with NaN)
* Standardized categorical columns like Race, Gender, and Vehicle Type
* Optimized data types for better performance
* Created useful features like month and hour for analysis

The cleaned dataset was saved as:
cleaned_traffic_violations.csv

---

### Exploratory Data Analysis (EDA)

I performed EDA to understand the data and answer key questions such as:

* What are the most common violation types?
* Which vehicle types are involved the most?
* How violations vary by gender and race?
* How many cases involve accidents or alcohol?
* How violations change based on time and date?

I used bar charts, count plots, and distribution graphs for visualization.

---

### SQL Integration

PostgreSQL was used to store the cleaned dataset.
This helps in handling large data efficiently and performing faster queries.
The table created was named traffic_violations.

---

### Streamlit Dashboard

I created an interactive dashboard using Streamlit where users can:

* Filter data by Gender, Race, Vehicle Type, and Date
* View key metrics like total violations, accident cases, and alcohol-related cases
* See visual charts such as violation types, vehicle distribution, and gender distribution
* View the dataset in table format

The dashboard makes the analysis simple and user-friendly.

---

### Key Insights

From the analysis, I observed that:

* Warning violations are higher than citations
* Automobiles are the most common vehicle type in violations
* Male drivers have more violations compared to others
* Some locations show higher traffic incident frequency

---

### Challenges Faced

* Handling a very large dataset (10 lakh+ rows)
* Missing and inconsistent values
* Duplicate records with multiple charges
* Incorrect coordinate values
* Optimizing dashboard performance

---

### How to Run the Project

Step 1: Install required libraries
pip install pandas numpy matplotlib plotly streamlit psycopg2

Step 2: Run the cleaning script
python cleaning.py

Step 3: Run the Streamlit dashboard
streamlit run app.py

Then open the browser at:
http://localhost:8501

---

### Conclusion

This project helped me understand real-world data cleaning, EDA, SQL integration, and dashboard development.
By converting raw traffic violations data into an interactive dashboard, I was able to generate meaningful insights that can help in improving road safety and decision-making.
