# Yahoo_linearregression_project

📈 Yahoo Stock Price Prediction using Linear Regression

📌 Overview :

The Yahoo Stock Price Prediction project predicts the future closing price of stocks based on historical price data using Linear Regression.
The dataset is fetched directly from Yahoo Finance API and preprocessed for accurate forecasting.


Key Highlights :

🌐 Collected real-time stock data using Yahoo Finance API 

🔍 Built a Linear Regression model to predict stock prices

📈 Visualized closing price trends for insights 

📊 Evaluated performance using R² Score & RMSE

🐳 Dockerized deployment for real-time usage 


📂 Dataset :

* Source: [Yahoo Finance API](https://finance.yahoo.com/)
  
* Shape:  1259 rows × 6 features (update using df.shape)

* Features:

   Date → Trading date

   Open → Opening price

   High → Highest price

   Low → Lowest price

   Close → Closing price (Target)

   Volume → Number of shares traded


🧠 Tech Stack :

Language → Python 

ML Algorithm → Linear Regression

Data Collection → Yahoo Finance API

Libraries → Pandas, NumPy, Scikit-learn, Matplotlib

Deployment → Docker 


🚀 Features :

✅ Fetches data from Yahoo Finance API

✅ Performs data cleaning & preprocessing

✅ Linear Regression model training

✅ Model evaluation using R² & RMSE

✅ Visualizations for stock price trends

✅ Dockerized deployment for real-time predictions


📊 Model Evaluation :

| Metric                              | Score |
| ----------------------------------- | ----- |
| **R² Score**                        | 99.5% |
| **MAE**                             | 195.3 |


🌐 Deployment (Dockerized) :

1️⃣ Build Docker Image :

docker build -t ml-yahoo-app .

2️⃣ Run Docker Container :

docker run -d -p 5000:5000 ml-yahoo-app

3️⃣ Access the Application :http://localhost:5000


🤝 Contribution :

Contributions are welcome! 🎉, If you'd like to improve this project, Feel free to:

- **Fork** the repository 🍴
  
- **Create a feature branch**  

- **Submit a pull request** 🚀  

Your feedback, ideas, and suggestions are always appreciated! 🙌


👨‍💻 Author :

Abinnu John Peter.P

📧 Email: abinnu75@gmail.com

🔗 LinkedIn : www.linkedin.com/in/abinnu
