# 🚀 Enhanced US Stock Market Dashboard

A comprehensive stock screening dashboard for all major US exchanges (NASDAQ, NYSE, AMEX) with advanced filtering capabilities and machine learning predictions.

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [What's New](#whats-new)
- [Installation](#installation)
- [Usage Guide](#usage-guide)
- [Architecture](#architecture)
- [Technical Details](#technical-details)
- [Performance Optimization](#performance-optimization)
- [Future Enhancements](#future-enhancements)

---

## 🎯 Overview

This enhanced dashboard extends the original **StockScreener_Streamlit** repository by adding support for all major US stock exchanges, implementing alphabetical filtering, and creating a professional dashboard interface. The application allows users to screen thousands of stocks using financial metrics, technical indicators, and machine learning predictions.

**Live Dashboard Statistics:**
- **Total Tickers**: 6,993 stocks
- **NASDAQ**: 3,854 stocks
- **NYSE**: 2,820 stocks
- **AMEX**: 298 stocks
- **Other Exchanges**: 21 stocks

---

## ✨ Key Features

### 1. **Multi-Exchange Support**
Screen stocks from all major US exchanges:
- NASDAQ
- New York Stock Exchange (NYSE)
- American Stock Exchange (AMEX)
- NYSE Arca
- BATS

### 2. **Alphabetical Ticker Filtering**
Quickly narrow down the ticker list by starting letter:
- Select single or multiple letters (A-Z)
- "Select All" for viewing all tickers
- "Clear All" for quick reset
- Real-time filtering with instant results

### 3. **Advanced Stock Screening**
Filter stocks by multiple criteria:
- **Sector**: Technology, Healthcare, Finance, etc.
- **Price Range**: Min/Max price filters
- **Financial Metrics**: P/E ratio, Market Cap, Revenue, etc.
- **Technical Indicators**: RSI, MACD, Moving Averages, Bollinger Bands

### 4. **Machine Learning Predictions**
Deep learning model predicts 10-day price movements:
- Binary classification (Up/Down)
- Trained on historical technical indicators
- Individual models for each stock
- Accuracy metrics displayed after training

### 5. **Professional Dashboard UI**
- Clean, organized sidebar with collapsible sections
- Real-time statistics display
- Interactive data tables with search functionality
- Progress indicators for long-running operations
- Responsive layout optimized for wide screens

### 6. **Performance Optimizations**
- Lazy loading: Only fetch detailed data when needed
- Configurable batch size (10-500 stocks)
- Streamlit caching for ticker data (24-hour TTL)
- Efficient FTP-based ticker retrieval

---

## 🆕 What's New

### Enhancements Over Original Repository

| Feature | Original | Enhanced |
|---------|----------|----------|
| **Exchange Coverage** | NASDAQ-100 only (100 stocks) | All US exchanges (6,993 stocks) |
| **Ticker Source** | Wikipedia scraping | Official NASDAQ FTP server |
| **Alphabetical Filter** | ❌ Not available | ✅ Multi-select A-Z filter |
| **Exchange Filter** | ❌ Not available | ✅ Multi-select exchange filter |
| **Data Loading** | Auto-loads all stocks | ✅ On-demand loading with batch control |
| **UI Layout** | Simple sidebar | ✅ Professional dashboard with sections |
| **Performance** | Loads 100 stocks automatically | ✅ User-controlled loading (10-500 stocks) |
| **Statistics Display** | Basic ticker count | ✅ Comprehensive metrics with deltas |

---

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager
- Internet connection (for fetching stock data)

### Step 1: Clone the Repository

```bash
git clone https://github.com/TheAIQuant/StockScreener_Streamlit.git
cd StockScreener_Streamlit
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
- `streamlit==1.29.0`
- `pandas==1.5.3`
- `numpy==1.23.4`
- `yfinance==0.2.12`
- `beautifulsoup4==4.12.2`
- `tensorflow==2.13.0`
- `scikit-learn==1.2.1`
- `matplotlib==3.7.0`
- `requests==2.31.0`

### Step 3: Run the Enhanced Dashboard

```bash
streamlit run dashboard_app.py
```

The dashboard will open automatically in your default browser at `http://localhost:8501`.

---

## 📖 Usage Guide

### Step-by-Step Workflow

#### 1. **Select Exchanges**
- In the sidebar under "📊 Exchange Selection"
- Choose one or more exchanges: NASDAQ, NYSE, AMEX
- Default: NASDAQ is pre-selected

#### 2. **Filter by Letter**
- Under "🔤 Alphabetical Filter"
- Option 1: Check "Select All" for all tickers
- Option 2: Uncheck "Select All" and manually select letters
- Click "Clear All" to reset selection

#### 3. **View Filtered Tickers**
- Click "📋 View Filtered Tickers" expander
- Browse the filtered ticker list in a searchable table
- Columns: ticker, company, exchange, sector

#### 4. **Load Stock Data**
- Under "📊 Load Stock Data" section
- Set "Max stocks to load" (10-500)
- Click "🔄 Load Stock Data" button
- Wait for detailed data to load (shows progress)

#### 5. **Apply Advanced Filters**
Once stock data is loaded, additional filters appear:
- **Sector**: Select specific industry sector
- **Price Range**: Set min/max price bounds
- **Metric Filter**: Choose financial metric + operator + value
- **Technical Indicator**: Choose indicator + operator + value

#### 6. **Screen Stocks**
- Click "🔍 Apply Filters" to see matching stocks
- Results displayed in tabs (one per stock)
- Each tab shows:
  - Financial metrics
  - Price chart
  - Technical indicators

#### 7. **Train & Predict** (Optional)
- Click "🤖 Train & Predict" to use ML predictions
- Models train on historical data (may take several minutes)
- Predictions show probability of 10-day price increase
- Only stocks with prediction > 0.5 are displayed

---

## 🏗️ Architecture

### Project Structure

```
StockScreener_Streamlit/
├── dashboard_app.py          # Enhanced dashboard (NEW)
├── ticker_loader.py          # US exchange ticker loader (NEW)
├── app.py                    # Original NASDAQ-100 app
├── screener.py               # Stock screener logic
├── stock.py                  # Stock class and utilities
├── requirements.txt          # Python dependencies
├── README.md                 # Original documentation
└── README_ENHANCED.md        # This file (NEW)
```

### Key Modules

#### `ticker_loader.py` (NEW)
Fetches all US stock tickers from the official NASDAQ FTP server.

**Functions:**
- `fetch_nasdaq_tickers()`: Gets NASDAQ-listed stocks
- `fetch_other_exchange_tickers()`: Gets NYSE, AMEX, etc.
- `get_all_us_tickers()`: Combines all exchanges
- `filter_by_exchange()`: Filters by selected exchanges
- `filter_by_alphabet()`: Filters by starting letter
- `get_ticker_stats()`: Returns exchange distribution stats

**Data Source:**
- FTP Server: `ftp.nasdaqtrader.com`
- Files: `nasdaqlisted.txt`, `otherlisted.txt`
- Update Frequency: Daily (cached for 24 hours)

#### `dashboard_app.py` (NEW)
Main entry point for the enhanced dashboard.

**Key Features:**
- Sidebar filter creation
- Dashboard header with statistics
- Lazy loading of stock data
- Integration with original screener logic
- Professional UI layout

#### `screener.py` (Original)
Core screening and ML prediction logic.

**Key Classes:**
- `StockScreener`: Main screener class
  - `apply_filters()`: Filters stocks by criteria
  - `train_models()`: Trains ML models
  - `predict_stocks()`: Makes predictions
  - `create_app()`: Creates Streamlit UI (original)

#### `stock.py` (Original)
Stock data fetching and processing.

**Key Classes:**
- `Stock`: Represents a single stock
  - Fetches price from Yahoo Finance
  - Calculates technical indicators
  - Scrapes financial metrics

**Technical Indicators:**
- 20-day Moving Average (MA20)
- 50-day Moving Average (MA50)
- Relative Strength Index (RSI)
- MACD (Moving Average Convergence Divergence)
- Bollinger Bands (Upper/Lower)

---

## 🔧 Technical Details

### Data Sources

#### 1. **Ticker Lists**
- **Source**: NASDAQ FTP Server (`ftp.nasdaqtrader.com`)
- **Files**: 
  - `nasdaqlisted.txt`: NASDAQ stocks
  - `otherlisted.txt`: NYSE, AMEX, etc.
- **Update Frequency**: Daily
- **Caching**: 24 hours via Streamlit `@st.cache_data`

#### 2. **Stock Prices**
- **Source**: Yahoo Finance (via web scraping)
- **Method**: BeautifulSoup HTML parsing
- **Caching**: 23 hours via Streamlit `@st.cache_data`

#### 3. **Historical Data**
- **Source**: Yahoo Finance (via `yfinance` library)
- **Date Range**: 2015-01-01 to present
- **Frequency**: Daily OHLCV data
- **Caching**: 23 hours via Streamlit `@st.cache_data`

#### 4. **Financial Metrics**
- **Source**: Yahoo Finance Key Statistics page
- **Method**: BeautifulSoup HTML parsing
- **Metrics**: 30+ financial ratios and indicators
- **Caching**: 23 hours via Streamlit `@st.cache_data`

### Machine Learning Model

#### Architecture
- **Type**: Sequential Neural Network (Keras/TensorFlow)
- **Layers**:
  1. Dense(64, activation='relu', input_shape=(6,))
  2. Dense(32, activation='relu')
  3. Dense(1, activation='sigmoid')
- **Optimizer**: Adam
- **Loss Function**: Binary Crossentropy
- **Metrics**: Accuracy

#### Training
- **Input Features**: 6 technical indicators (MA20, MA50, RSI, MACD, Upper Band, Lower Band)
- **Label**: Binary (1 if price increases in 10 days, 0 otherwise)
- **Epochs**: 35
- **Normalization**: StandardScaler (scikit-learn)
- **Training Data**: Historical data excluding last 10 days

#### Prediction
- **Input**: Today's technical indicators
- **Output**: Probability of price increase (0-1)
- **Threshold**: 0.5 (stocks with prediction > 0.5 are shown)

### Performance Considerations

#### Caching Strategy
All expensive operations are cached using Streamlit's caching decorators:
- `@st.cache_data(ttl=24*3600)`: Ticker data (24 hours)
- `@st.cache_data(ttl=23*3600)`: Stock prices, historical data, metrics (23 hours)
- `@st.cache_resource(ttl=23*3600)`: Stock objects (23 hours)

#### Lazy Loading
The enhanced dashboard uses lazy loading to improve initial load time:
1. **Phase 1**: Load ticker list only (~7,000 tickers, fast)
2. **Phase 2**: User applies filters (instant, no API calls)
3. **Phase 3**: User clicks "Load Stock Data" (fetches detailed data for selected stocks)

This approach reduces initial load time from several minutes to a few seconds.

#### Batch Size Control
Users can control how many stocks to load (10-500):
- **Small batches (10-50)**: Fast loading, good for testing
- **Medium batches (50-200)**: Balanced performance
- **Large batches (200-500)**: Comprehensive analysis, slower loading

---

## ⚡ Performance Optimization

### Tips for Faster Performance

1. **Use Alphabetical Filtering First**
   - Filter to 1-2 letters before loading data
   - Reduces API calls to Yahoo Finance

2. **Start with Small Batch Sizes**
   - Begin with 10-20 stocks to test filters
   - Increase batch size once you've refined your criteria

3. **Leverage Caching**
   - Data is cached for 23-24 hours
   - Subsequent runs within this window are much faster

4. **Avoid Training on Large Datasets**
   - ML training can take 5-10 minutes for 100+ stocks
   - Use "Apply Filters" first to narrow down candidates
   - Only use "Train & Predict" on final shortlist

5. **Use Exchange Filters**
   - If you only need NASDAQ stocks, deselect NYSE and AMEX
   - Reduces the ticker pool from 6,993 to 3,854

### Benchmarks

**Initial Load Time:**
- Ticker list (6,993 stocks): ~5 seconds
- Dashboard UI rendering: ~1 second
- **Total**: ~6 seconds

**Stock Data Loading:**
- 10 stocks: ~15 seconds
- 50 stocks: ~60 seconds
- 100 stocks: ~120 seconds
- 500 stocks: ~10 minutes

**ML Training & Prediction:**
- 10 stocks: ~30 seconds
- 50 stocks: ~3 minutes
- 100 stocks: ~6 minutes

*(Benchmarks measured on a standard cloud VM with 2 vCPUs)*

---

## 🔮 Future Enhancements

### Planned Features

1. **Sector-Specific Filtering**
   - Pre-fetch sector data from Yahoo Finance
   - Replace "Unknown" sectors with actual classifications
   - Add sector-based alphabetical grouping

2. **Advanced Chart Visualizations**
   - Interactive Plotly charts (replace Matplotlib)
   - Candlestick charts with volume overlay
   - Technical indicator overlays on price charts

3. **Portfolio Management**
   - Save favorite stocks
   - Create custom watchlists
   - Track portfolio performance

4. **Real-Time Data**
   - WebSocket integration for live prices
   - Intraday data support
   - Real-time alerts for price movements

5. **Enhanced ML Models**
   - LSTM networks for time-series prediction
   - Multi-day prediction (1, 5, 10, 30 days)
   - Confidence intervals for predictions
   - Model performance metrics (precision, recall, F1)

6. **Export Functionality**
   - Export filtered stocks to CSV
   - Generate PDF reports
   - Email alerts for matching stocks

7. **Backtesting Framework**
   - Test screening strategies on historical data
   - Calculate returns and Sharpe ratios
   - Compare strategy performance

8. **API Integration**
   - REST API for programmatic access
   - Webhook support for external integrations
   - Scheduled screening jobs

### Known Limitations

1. **Sector Data**: Currently shows "Unknown" for most stocks (requires additional API calls)
2. **Data Freshness**: Yahoo Finance data may have 15-20 minute delay
3. **Rate Limiting**: Yahoo Finance may throttle requests for large batches
4. **Model Accuracy**: ML predictions are experimental and should not be used as sole investment advice
5. **Historical Data**: Limited to data from 2015 onwards

---

## 📄 License

This project extends the original **StockScreener_Streamlit** repository by TheAIQuant. Please refer to the original repository for licensing information.

---

## 🙏 Acknowledgments

- **Original Repository**: [TheAIQuant/StockScreener_Streamlit](https://github.com/TheAIQuant/StockScreener_Streamlit)
- **Data Sources**: 
  - NASDAQ FTP Server (ticker lists)
  - Yahoo Finance (prices, historical data, metrics)
- **Libraries**: 
  - Streamlit (UI framework)
  - yfinance (Yahoo Finance API)
  - TensorFlow/Keras (ML models)
  - pandas, numpy (data processing)

---

## 📞 Support

For questions, issues, or feature requests related to the enhanced dashboard, please open an issue on the GitHub repository.

**Happy Stock Screening! 🚀📈**
