"""
US Stock Ticker Loader Module
Fetches all tickers from NASDAQ, NYSE, and AMEX exchanges
"""

import ftplib
import io
import pandas as pd
import streamlit as st
from typing import List, Dict


@st.cache_data(ttl=24*3600, show_spinner=False)
def fetch_nasdaq_tickers() -> pd.DataFrame:
    """
    Fetch NASDAQ-listed tickers from the official NASDAQ FTP server.
    
    Returns:
        DataFrame with columns: ticker, company, exchange, sector
    """
    try:
        ftp = ftplib.FTP('ftp.nasdaqtrader.com')
        ftp.login()
        ftp.cwd('SymbolDirectory')
        
        # Download nasdaqlisted.txt
        data = io.BytesIO()
        ftp.retrbinary('RETR nasdaqlisted.txt', data.write)
        ftp.quit()
        
        # Parse the file
        data.seek(0)
        df = pd.read_csv(data, sep='|')
        
        # Remove the last row (file creation timestamp)
        df = df[:-1]
        
        # Filter out test symbols and select relevant columns
        df = df[df['Test Issue'] == 'N']
        df = df[['Symbol', 'Security Name', 'ETF', 'Financial Status']]
        
        # Filter out ETFs and non-normal status stocks
        df = df[df['ETF'] == 'N']
        df = df[df['Financial Status'] == 'N']
        
        # Rename columns
        df = df.rename(columns={
            'Symbol': 'ticker',
            'Security Name': 'company'
        })
        
        # Add exchange column
        df['exchange'] = 'NASDAQ'
        
        # Add placeholder sector (will be fetched from Yahoo Finance)
        df['sector'] = 'Unknown'
        
        return df[['ticker', 'company', 'exchange', 'sector']]
        
    except Exception as e:
        st.error(f"Error fetching NASDAQ tickers: {e}")
        return pd.DataFrame(columns=['ticker', 'company', 'exchange', 'sector'])


@st.cache_data(ttl=24*3600, show_spinner=False)
def fetch_other_exchange_tickers() -> pd.DataFrame:
    """
    Fetch NYSE and AMEX tickers from the official NASDAQ FTP server.
    
    Returns:
        DataFrame with columns: ticker, company, exchange, sector
    """
    try:
        ftp = ftplib.FTP('ftp.nasdaqtrader.com')
        ftp.login()
        ftp.cwd('SymbolDirectory')
        
        # Download otherlisted.txt
        data = io.BytesIO()
        ftp.retrbinary('RETR otherlisted.txt', data.write)
        ftp.quit()
        
        # Parse the file
        data.seek(0)
        df = pd.read_csv(data, sep='|')
        
        # Remove the last row (file creation timestamp)
        df = df[:-1]
        
        # Select relevant columns
        df = df[['ACT Symbol', 'Security Name', 'Exchange', 'ETF', 'Test Issue']]
        
        # Filter out test symbols and ETFs
        df = df[df['Test Issue'] == 'N']
        df = df[df['ETF'] == 'N']
        
        # Rename columns
        df = df.rename(columns={
            'ACT Symbol': 'ticker',
            'Security Name': 'company',
            'Exchange': 'exchange'
        })
        
        # Map exchange codes to names
        exchange_map = {
            'N': 'NYSE',
            'A': 'AMEX',
            'P': 'NYSE Arca',
            'Z': 'BATS',
            'Q': 'NASDAQ'
        }
        df['exchange'] = df['exchange'].map(exchange_map)
        
        # Add placeholder sector
        df['sector'] = 'Unknown'
        
        return df[['ticker', 'company', 'exchange', 'sector']]
        
    except Exception as e:
        st.error(f"Error fetching other exchange tickers: {e}")
        return pd.DataFrame(columns=['ticker', 'company', 'exchange', 'sector'])


@st.cache_data(ttl=24*3600, show_spinner=False)
def get_all_us_tickers() -> pd.DataFrame:
    """
    Get all US stock tickers from NASDAQ, NYSE, and AMEX.
    
    Returns:
        DataFrame with columns: ticker, company, exchange, sector
    """
    nasdaq_df = fetch_nasdaq_tickers()
    other_df = fetch_other_exchange_tickers()
    
    # Combine both dataframes
    all_tickers = pd.concat([nasdaq_df, other_df], ignore_index=True)
    
    # Remove duplicates (keep first occurrence)
    all_tickers = all_tickers.drop_duplicates(subset='ticker', keep='first')
    
    # Sort by ticker
    all_tickers = all_tickers.sort_values('ticker').reset_index(drop=True)
    
    return all_tickers


def filter_by_exchange(df: pd.DataFrame, exchanges: List[str]) -> pd.DataFrame:
    """
    Filter tickers by selected exchanges.
    
    Args:
        df: DataFrame with ticker data
        exchanges: List of exchange names to include
        
    Returns:
        Filtered DataFrame
    """
    if not exchanges or 'All' in exchanges:
        return df
    return df[df['exchange'].isin(exchanges)]


def filter_by_alphabet(df: pd.DataFrame, letters: List[str]) -> pd.DataFrame:
    """
    Filter tickers by starting letter(s).
    
    Args:
        df: DataFrame with ticker data
        letters: List of letters to filter by (e.g., ['A', 'B'])
        
    Returns:
        Filtered DataFrame
    """
    if not letters or 'All' in letters:
        return df
    
    # Filter tickers that start with any of the selected letters
    mask = df['ticker'].str[0].isin(letters)
    return df[mask]


def get_ticker_stats(df: pd.DataFrame) -> Dict[str, int]:
    """
    Get statistics about the ticker dataset.
    
    Args:
        df: DataFrame with ticker data
        
    Returns:
        Dictionary with statistics
    """
    stats = {
        'total': len(df),
        'nasdaq': len(df[df['exchange'] == 'NASDAQ']),
        'nyse': len(df[df['exchange'] == 'NYSE']),
        'amex': len(df[df['exchange'] == 'AMEX']),
        'other': len(df[~df['exchange'].isin(['NASDAQ', 'NYSE', 'AMEX'])])
    }
    return stats


if __name__ == '__main__':
    # Test the module
    print("Fetching all US tickers...")
    tickers = get_all_us_tickers()
    print(f"\nTotal tickers: {len(tickers)}")
    print(f"\nFirst 10 tickers:")
    print(tickers.head(10))
    print(f"\nExchange distribution:")
    print(tickers['exchange'].value_counts())
