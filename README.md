# Bitcoin Price Prediction using LSTM & RandomForest

A machine learning project that predicts Bitcoin price movements using historical price data. This project implements both LSTM neural networks and Random Forest models with a Flask web application for easy predictions.

## 🎯 Features

- **Data Analysis**: Comprehensive exploratory data analysis of Bitcoin historical prices (2014-2022)
- **Price Prediction**: Predict Bitcoin closing prices using two models:
  - **RandomForest Regressor** (Primary model)
  - **Linear Regression** (Alternative)
- **Web Interface**: Flask-based GUI for real-time predictions
- **Model Evaluation**: Multiple metrics (RMSE, MSE, MAE, R² Score, Variance Score)
- **30-Day Forecast**: Generate predictions for the next 30 days
- **Time-Series Analysis**: Year-by-year analysis and trend visualization

## 📊 Dataset

- **Source**: BTC-USD historical data (2014-2022)
- **Features**: Date, Open, High, Low, Close, Adj Close, Volume
- **Total Records**: 2,713 days of Bitcoin price data
- **File**: `BTC-USD.csv`

## 🏗️ Project Structure

```
Bitcoin-Price-Prediction/
├── app.py                          # Flask web application
├── model.pkl                       # Trained RandomForest model
├── BTC-USD.csv                     # Historical Bitcoin data
├── bitcoin-price-prediction-using-lstm-checkpoint.ipynb  # Main analysis notebook
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── templates/
│   └── index1.html                # Web UI form
├── static/
│   └── css/
│       └── style1.css             # Styling for web interface
└── first half/
    └── (Earlier analysis files)
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.13+
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Mr-Moosa-official/Bitcoin-Price-Prediction-using-LSTM.git
cd Bitcoin-Price-Prediction-using-LSTM
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Flask Application
```bash
python app.py
```

The application will start at `http://localhost:5000`

## 💻 How to Use

### Via Web Interface

1. Open your browser and navigate to `http://localhost:5000`
2. Fill in the Bitcoin price data:
   - **Date**: Enter in format `YYYY-MM-DD` (e.g., `2024-05-13`)
   - **Open**: Opening price
   - **High**: Highest price for that day
   - **Low**: Lowest price for that day
   - **Close**: Closing price
   - **Adj Close**: Adjusted closing price
3. Click the **Predict** button
4. The predicted volume will be displayed below

### Example Input
```
Date: 2024-05-13
Open: 61430.25
High: 63285.50
Low: 60655.10
Close: 61151.15
Adj Close: 61151.15
```

### Via Jupyter Notebook

Run the analysis notebook for detailed exploration:
```bash
jupyter notebook bitcoin-price-prediction-using-lstm-checkpoint.ipynb
```

## 📈 Model Performance

### Training Results (RandomForest Model)

**Training Data:**
- RMSE: 798.15
- MSE: 637,038.45
- MAE: 604.04
- R² Score: 0.9927
- Explained Variance: 0.9927

**Testing Data:**
- RMSE: 2,290.82
- MSE: 5,247,861.62
- MAE: 1,762.42
- R² Score: 0.9357
- Explained Variance: 0.9394

## 📊 Key Insights

- Bitcoin showed significant growth from 2017-2021
- The model explains ~93% of variance in test data
- Training R² of 0.993 indicates excellent fit
- Time-series patterns are well captured by the RandomForest model

## 🔧 Technical Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Flask (Python web framework) |
| **ML Models** | scikit-learn (RandomForest, LinearRegression) |
| **Data Processing** | pandas, numpy |
| **Visualization** | Plotly, Matplotlib |
| **Data Scaling** | MinMaxScaler (scikit-learn) |
| **Frontend** | HTML, CSS |

## 📝 Dependencies

```
numpy>=2.4.4
pandas>=3.0.3
scikit-learn>=1.8.0
matplotlib>=3.10.9
plotly>=6.7.0
flask>=3.1.3
joblib>=1.5.3
```

## 🎓 Notebook Contents

The Jupyter notebook includes:

1. **Data Loading & Exploration**
   - Dataset overview and shape
   - Statistical summary
   - Missing value detection

2. **Exploratory Data Analysis**
   - Year-by-year price trends (2014-2022)
   - Monthly comparisons
   - Price range analysis

3. **Data Preprocessing**
   - MinMax normalization
   - Train-test split (60-40)
   - Time-series feature engineering

4. **Model Building & Training**
   - RandomForest Regressor training
   - Model evaluation with multiple metrics
   - Prediction generation

5. **30-Day Forecast**
   - Future price predictions
   - Visualization of predictions

## ⚠️ Important Notes

- **Date Requirement**: The date you enter must exist in the `BTC-USD.csv` dataset
- **Date Format**: Use `YYYY-MM-DD` format for date input
- **Numeric Values**: All price fields must be valid numbers
- **Model Scope**: This model predicts volume based on price data; predictions are based on historical patterns

## 🐛 Troubleshooting

### "Date not found in dataset"
- Ensure the date exists in `BTC-USD.csv`
- Use format `YYYY-MM-DD`
- Check that the date is between 2014-09-17 and 2022-02-19

### "Invalid numeric input"
- Ensure all price fields contain valid numbers
- Do not include currency symbols
- Use decimal notation (e.g., `61430.25`)

### Port 5000 already in use
```bash
# Use a different port
python -c "from app import app; app.run(port=5001)"
```

## 📚 References

- [scikit-learn Documentation](https://scikit-learn.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Pandas Documentation](https://pandas.pydata.org/)

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💼 Author

**Mr. Moosa**
- GitHub: [@Mr-Moosa-official](https://github.com/Mr-Moosa-official)

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues or questions, please open an issue on the [GitHub repository](https://github.com/Mr-Moosa-official/Bitcoin-Price-Prediction-using-LSTM/issues).

---

**Last Updated**: May 13, 2026
