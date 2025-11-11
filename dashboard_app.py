"""
Enhanced US Stock Dashboard
Supports all US exchanges with alphabetical filtering
"""

## IMPORT UTILS FUNCTIONS ##
from screener import StockScreener, get_stocks
from ticker_loader import (
    get_all_us_tickers, 
    filter_by_exchange, 
    filter_by_alphabet,
    get_ticker_stats
)
import streamlit as st
import pandas as pd


def create_sidebar_filters():
    """
    Create enhanced sidebar filters for the dashboard.
    
    Returns:
        tuple: (selected_exchanges, selected_letters, other_filters)
    """
    st.sidebar.title("🎯 Dashboard Filters")
    
    # Exchange Filter Section
    st.sidebar.markdown("### 📊 Exchange Selection")
    all_exchanges = ['NASDAQ', 'NYSE', 'AMEX']
    selected_exchanges = st.sidebar.multiselect(
        "Select Exchanges",
        options=all_exchanges,
        default=['NASDAQ'],
        help="Choose which stock exchanges to include"
    )
    
    # Alphabetical Filter Section
    st.sidebar.markdown("### 🔤 Alphabetical Filter")
    alphabet = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    
    # Create a more user-friendly interface with columns
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        select_all_letters = st.checkbox("Select All", value=True, key="select_all_letters")
    
    with col2:
        if st.button("Clear All", key="clear_letters"):
            st.session_state.selected_letters = []
    
    if select_all_letters:
        selected_letters = alphabet
    else:
        selected_letters = st.sidebar.multiselect(
            "Starting Letter(s)",
            options=alphabet,
            default=['A'],
            help="Filter stocks by their starting letter"
        )
    
    st.sidebar.markdown("---")
    
    # Stock Filters Section
    st.sidebar.markdown("### 📈 Stock Filters")
    
    return selected_exchanges, selected_letters


def display_dashboard_header(ticker_stats, filtered_count):
    """
    Display the dashboard header with statistics.
    
    Args:
        ticker_stats: Dictionary with ticker statistics
        filtered_count: Number of tickers after filtering
    """
    st.markdown("""
        <style>
        .big-title {
            font-size: 3rem;
            font-weight: bold;
            text-align: center;
            color: #1f77b4;
            margin-bottom: 1rem;
        }
        .subtitle {
            font-size: 1.2rem;
            text-align: center;
            color: #666;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="big-title">🚀 US Stock Market Dashboard 📈</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Comprehensive Stock Screener for NASDAQ, NYSE & AMEX</div>', unsafe_allow_html=True)
    
    # Display statistics in columns
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Tickers", f"{ticker_stats['total']:,}")
    with col2:
        st.metric("NASDAQ", f"{ticker_stats['nasdaq']:,}")
    with col3:
        st.metric("NYSE", f"{ticker_stats['nyse']:,}")
    with col4:
        st.metric("AMEX", f"{ticker_stats['amex']:,}")
    with col5:
        st.metric("Filtered", f"{filtered_count:,}", delta=f"{filtered_count - ticker_stats['total']:,}")
    
    st.markdown("---")


def main():
    # Streamlit Config 
    st.set_page_config(
        page_title="US Stock Dashboard",
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    if 'all_tickers_df' not in st.session_state:
        with st.spinner("🔄 Loading ticker data from all US exchanges..."):
            st.session_state.all_tickers_df = get_all_us_tickers()
    
    if 'ticker_stats' not in st.session_state:
        st.session_state.ticker_stats = get_ticker_stats(st.session_state.all_tickers_df)
    
    # Create sidebar filters
    selected_exchanges, selected_letters = create_sidebar_filters()
    
    # Apply exchange and alphabetical filters
    filtered_df = st.session_state.all_tickers_df.copy()
    
    if selected_exchanges:
        filtered_df = filter_by_exchange(filtered_df, selected_exchanges)
    
    if selected_letters:
        filtered_df = filter_by_alphabet(filtered_df, selected_letters)
    
    # Display dashboard header with stats
    display_dashboard_header(st.session_state.ticker_stats, len(filtered_df))
    
    # Show filtered ticker preview
    with st.expander(f"📋 View Filtered Tickers ({len(filtered_df)} stocks)", expanded=False):
        st.dataframe(
            filtered_df,
            use_container_width=True,
            height=300
        )
    
    # Additional filters in sidebar
    st.sidebar.markdown("### 🎚️ Additional Filters")
    
    # Check if we have stocks loaded for detailed filtering
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Load Stock Data")
    
    # Limit the number of stocks to load for performance
    max_stocks = st.sidebar.number_input(
        "Max stocks to load",
        min_value=10,
        max_value=500,
        value=min(100, len(filtered_df)),
        step=10,
        help="Loading too many stocks may take time"
    )
    
    if st.sidebar.button("🔄 Load Stock Data", help="Load detailed data for filtered tickers"):
        if len(filtered_df) > 0:
            # Convert filtered dataframe to the format expected by get_stocks
            tickers_to_load = filtered_df.head(max_stocks).to_dict('records')
            
            with st.spinner(f"📊 Loading detailed data for {len(tickers_to_load)} stocks..."):
                st.session_state.stocks = get_stocks(tickers_to_load)
                st.success(f"✅ Loaded {len(st.session_state.stocks)} stocks successfully!")
        else:
            st.warning("⚠️ No tickers match your filter criteria. Please adjust your filters.")
            return
    
    # If stocks are loaded, show the screener interface
    if 'stocks' in st.session_state and len(st.session_state.stocks) > 0:
        st.markdown("### 🔍 Advanced Stock Screening")
        
        # Get unique sectors from loaded stocks
        sector_list = sorted(list(set(stock.sector for stock in st.session_state.stocks if stock.sector != 'Unknown')))
        selected_sector = st.sidebar.selectbox("Sector", ["All"] + sector_list)
        
        # Price filters
        st.sidebar.markdown("#### 💰 Price Range")
        col1, col2 = st.sidebar.columns(2)
        with col1:
            min_price = st.number_input("Min Price", value=0.0, step=0.01)
        with col2:
            max_price = st.number_input("Max Price", value=1000000.0, step=0.01)
        
        # Metric filters
        st.sidebar.markdown("#### 📊 Metric Filter")
        metric_list = sorted(list(set(metric for stock in st.session_state.stocks for metric in stock.metrics)))
        selected_metric = st.sidebar.selectbox("Metric", ["All"] + metric_list)
        
        if selected_metric != "All":
            metric_operator_list = [">", ">=", "<", "<=", "=="]
            selected_metric_operator = st.sidebar.selectbox("Operator", metric_operator_list)
            metric_value = st.sidebar.text_input("Value", "Enter value or the word price")
            try:
                metric_value = float(metric_value)
            except:
                pass
        else:
            selected_metric_operator = ">"
            metric_value = 0
        
        # Technical indicator filters
        st.sidebar.markdown("#### 📉 Technical Indicator Filter")
        indicator_list = sorted(list(set(indicator for stock in st.session_state.stocks 
                                        for indicator in stock.today_technical_indicators.keys())))
        selected_indicator = st.sidebar.selectbox("Indicator", ["All"] + indicator_list)
        
        if selected_indicator != "All":
            indicator_operator_list = [">", ">=", "<", "<=", "=="]
            selected_indicator_operator = st.sidebar.selectbox("Indicator Operator", indicator_operator_list)
            indicator_value = st.sidebar.text_input("Indicator Value", "Enter value or the word price")
            try:
                indicator_value = float(indicator_value)
            except:
                pass
        else:
            selected_indicator_operator = ">"
            indicator_value = 0
        
        # Import filter functions
        from stock import filter_sector, filter_price, filter_metric, filter_technical_indicator
        
        # Build filters list
        filters = []
        if selected_sector != "All":
            filters.append(lambda stock: filter_sector(stock, selected_sector))
        if selected_metric != "All":
            filters.append(lambda stock: filter_metric(stock, selected_metric, selected_metric_operator, metric_value))
        if selected_indicator != "All":
            filters.append(lambda stock: filter_technical_indicator(stock, selected_indicator, selected_indicator_operator, indicator_value))
        filters.append(lambda stock: filter_price(stock, min_price, max_price))
        
        # Create screener instance
        screener = StockScreener(st.session_state.stocks, filters)
        
        # Action buttons
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🎬 Actions")
        
        col1, col2 = st.sidebar.columns(2)
        
        with col1:
            if st.button("🔍 Apply Filters", use_container_width=True):
                from screener import display_filtered_stocks
                filtered_stocks = screener.apply_filters()
                st.success(f'✅ Found {len(filtered_stocks)} stocks matching criteria!')
                display_filtered_stocks(filtered_stocks, selected_metric, selected_indicator)
        
        with col2:
            if st.button("🤖 Train & Predict", use_container_width=True):
                from screener import display_filtered_stocks
                with st.spinner("🧠 Training models..."):
                    filtered_stocks = screener.train_models()
                with st.spinner("🔮 Making predictions..."):
                    predicted_stocks = screener.predict_stocks(filtered_stocks)
                st.success(f'✅ Predicted {len(predicted_stocks)} stocks likely to rise!')
                display_filtered_stocks(predicted_stocks, selected_metric, selected_indicator, screener.models)
    else:
        st.info("👆 Click 'Load Stock Data' in the sidebar to begin screening stocks.")
        
        # Show some helpful information
        st.markdown("""
        ### 📚 How to Use This Dashboard
        
        1. **Select Exchanges**: Choose which exchanges to include (NASDAQ, NYSE, AMEX)
        2. **Filter by Letter**: Select starting letters to narrow down the ticker list
        3. **Load Stock Data**: Click the button in the sidebar to load detailed stock information
        4. **Apply Filters**: Use sector, price, metrics, and technical indicators to screen stocks
        5. **Train & Predict**: Use machine learning to predict which stocks might rise
        
        ### 🎯 Features
        
        - **Multi-Exchange Support**: Screen stocks from NASDAQ, NYSE, and AMEX
        - **Alphabetical Filtering**: Quickly narrow down tickers by starting letter
        - **Advanced Metrics**: Filter by financial metrics and technical indicators
        - **ML Predictions**: Deep learning model predicts 10-day price movements
        - **Real-time Data**: Fetches current prices and metrics from Yahoo Finance
        
        ### ⚡ Performance Tips
        
        - Start with a smaller number of stocks (50-100) for faster loading
        - Use alphabetical filtering to reduce the dataset before loading
        - The ML training can take several minutes for large datasets
        """)


if __name__ == '__main__':
    main()
