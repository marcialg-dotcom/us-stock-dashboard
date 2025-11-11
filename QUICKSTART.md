# 🚀 Quick Start Guide

Get up and running with the Enhanced US Stock Dashboard in 5 minutes!

## Installation

### Step 1: Install Dependencies

```bash
cd StockScreener_Streamlit
sudo pip3 install -r requirements.txt
```

### Step 2: Launch the Dashboard

```bash
streamlit run dashboard_app.py
```

The dashboard will open in your browser at `http://localhost:8501`.

---

## First-Time Usage

### Basic Workflow

The dashboard is designed to be intuitive, but here's a quick walkthrough for first-time users.

#### 1. **Wait for Initial Load** (5-10 seconds)
When you first open the dashboard, it will automatically fetch the ticker list from the NASDAQ FTP server. You'll see a loading message: "🔄 Loading ticker data from all US exchanges..."

Once loaded, you'll see the main dashboard with statistics showing **6,993 total tickers** across all exchanges.

#### 2. **Apply Basic Filters** (Optional)
Before loading detailed stock data, you can narrow down the ticker list using the sidebar filters:

**Exchange Filter:**
- By default, NASDAQ is selected
- Click the dropdown to add NYSE or AMEX
- You can select multiple exchanges

**Alphabetical Filter:**
- "Select All" is checked by default (shows all letters)
- Uncheck it to manually select specific letters
- Example: Select only "A" and "B" to see stocks starting with those letters

The "Filtered" metric in the dashboard header will update in real-time as you apply filters.

#### 3. **Load Stock Data**
Once you're happy with your filtered ticker list, scroll down in the sidebar to the "📊 Load Stock Data" section:

1. Set "Max stocks to load" (start with 50-100 for faster results)
2. Click the "🔄 Load Stock Data" button
3. Wait for the data to load (progress bar will show status)

**Note**: Loading stock data fetches prices, historical data, and metrics from Yahoo Finance. This can take 1-2 minutes for 100 stocks.

#### 4. **Apply Advanced Filters** (After Data Loads)
Once stock data is loaded, additional filter options appear in the sidebar:

**Sector Filter:**
- Select a specific industry sector (e.g., Technology, Healthcare)
- Or leave as "All" to include all sectors

**Price Range:**
- Set minimum and maximum price bounds
- Example: Min Price = 10, Max Price = 500

**Metric Filter:**
- Choose a financial metric (e.g., "profit_margin")
- Select an operator (>, >=, <, <=, ==)
- Enter a value or the word "price"

**Technical Indicator Filter:**
- Choose an indicator (e.g., "RSI", "MA20")
- Select an operator
- Enter a value or the word "price"

#### 5. **View Results**
Click one of the action buttons at the bottom of the sidebar:

**🔍 Apply Filters:**
- Shows all stocks matching your criteria
- Results displayed in tabs (one per stock)
- Each tab shows metrics, price chart, and indicators

**🤖 Train & Predict:**
- Trains ML models on filtered stocks
- Predicts which stocks are likely to rise in the next 10 days
- Only shows stocks with prediction > 0.5
- **Warning**: This can take 5-10 minutes for 100 stocks

---

## Example Scenarios

### Scenario 1: Find All Tech Stocks Under $100

1. **Exchange**: Select NASDAQ
2. **Alphabetical**: Select All
3. **Load Stock Data**: Set to 100 stocks, click Load
4. **Sector**: Select "Technology" (if available)
5. **Price Range**: Min = 0, Max = 100
6. Click **🔍 Apply Filters**

### Scenario 2: Find High RSI Stocks Starting with "A"

1. **Exchange**: Select NASDAQ
2. **Alphabetical**: Uncheck "Select All", select "A"
3. **Load Stock Data**: Set to 50 stocks, click Load
4. **Technical Indicator**: Select "RSI", operator ">", value "70"
5. Click **🔍 Apply Filters**

### Scenario 3: ML Predictions for NYSE Stocks

1. **Exchange**: Select NYSE
2. **Alphabetical**: Select "A" and "B" (to keep dataset small)
3. **Load Stock Data**: Set to 30 stocks, click Load
4. **Price Range**: Min = 10, Max = 200 (filter out penny stocks)
5. Click **🤖 Train & Predict**
6. Wait for training to complete (2-3 minutes)
7. View stocks predicted to rise

---

## Tips for Best Performance

### Start Small
When testing the dashboard for the first time, use small batch sizes (10-50 stocks). This allows you to quickly iterate on your filters without waiting for large datasets to load.

### Use Alphabetical Filtering
If you're only interested in specific stocks, use the alphabetical filter before loading data. For example, if you want to analyze Apple (AAPL), Amazon (AMZN), and AMD, just select "A" to reduce the dataset from 6,993 to ~600 stocks.

### Avoid Large ML Training Jobs
The "Train & Predict" feature is powerful but time-consuming. For best results, use "Apply Filters" first to narrow down to 20-50 candidate stocks, then run ML predictions on that smaller set.

### Leverage Caching
Once you've loaded stock data, it's cached for 23 hours. If you close and reopen the dashboard within that time window, the data will load instantly from cache.

### Check the Filtered Ticker Table
Before loading stock data, click the "📋 View Filtered Tickers" expander to preview which stocks will be loaded. This helps you verify your filters are working correctly.

---

## Troubleshooting

### Dashboard Won't Load
**Problem**: Browser shows "This site can't be reached" or connection error.

**Solution**: 
1. Check that Streamlit is running in your terminal
2. Look for the message: "You can now view your Streamlit app in your browser."
3. Copy the URL shown (usually `http://localhost:8501`)
4. Paste it into your browser

### Ticker Data Loading Forever
**Problem**: The "Loading ticker data" message never completes.

**Solution**:
1. Check your internet connection
2. The NASDAQ FTP server may be temporarily down
3. Wait 1-2 minutes and refresh the page
4. If it persists, check the terminal for error messages

### Stock Data Loading Fails
**Problem**: Clicking "Load Stock Data" shows errors or no data loads.

**Solution**:
1. Reduce the "Max stocks to load" to a smaller number (e.g., 10)
2. Yahoo Finance may be rate-limiting your requests
3. Wait a few minutes and try again
4. Check terminal for specific error messages

### ML Training Takes Too Long
**Problem**: "Train & Predict" runs for 10+ minutes without completing.

**Solution**:
1. Reduce the number of stocks by applying more filters first
2. Use alphabetical filtering to limit the dataset
3. Set "Max stocks to load" to 20-30 for ML predictions
4. Be patient - training 100 stocks can take 5-10 minutes

### "Unknown" Sectors
**Problem**: Most stocks show "Unknown" in the sector column.

**Solution**: This is expected behavior. The ticker loader fetches basic information from the NASDAQ FTP server, which doesn't include sector data. Sector information is only available after loading detailed stock data from Yahoo Finance. However, not all stocks have sector classifications available.

---

## Next Steps

Once you're comfortable with the basic workflow, explore the full documentation in `README_ENHANCED.md` to learn about:

- Advanced filtering techniques
- Machine learning model details
- Performance optimization strategies
- Architecture and technical details
- Future enhancements and roadmap

**Happy Stock Screening! 📈**
