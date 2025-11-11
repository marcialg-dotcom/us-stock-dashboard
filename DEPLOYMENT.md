# Deployment Guide

This guide explains how to deploy the Enhanced US Stock Dashboard to Streamlit Community Cloud.

## Prerequisites

- GitHub account
- Streamlit Community Cloud account (free, sign up with GitHub)

## Deployment Steps

### Step 1: Repository Setup ✅

The code is already in a GitHub repository at:
**https://github.com/marcialg-dotcom/us-stock-dashboard**

### Step 2: Sign in to Streamlit Community Cloud

1. Go to [https://share.streamlit.io/](https://share.streamlit.io/)
2. Click "Continue with GitHub"
3. Authorize Streamlit to access your GitHub account

### Step 3: Deploy the App

1. Click "New app" or "Create app" button
2. Fill in the deployment form:
   - **Repository**: `marcialg-dotcom/us-stock-dashboard`
   - **Branch**: `main`
   - **Main file path**: `dashboard_app.py`
3. Click "Deploy!"

### Step 4: Wait for Deployment

The deployment process typically takes 2-5 minutes. Streamlit will:
- Clone your repository
- Install dependencies from `requirements.txt`
- Start the application
- Provide you with a public URL

### Step 5: Access Your App

Once deployed, you'll receive a permanent URL like:
```
https://[your-app-name].streamlit.app
```

This URL will remain active and accessible to anyone with the link.

## Deployment Configuration

### Files Used for Deployment

- **`dashboard_app.py`**: Main application entry point
- **`requirements.txt`**: Python dependencies
- **`.streamlit/config.toml`**: Streamlit configuration
- **`ticker_loader.py`**: Ticker data module
- **`screener.py`**: Screening logic
- **`stock.py`**: Stock data fetching

### Resource Limits (Free Tier)

Streamlit Community Cloud free tier includes:
- **1 GB RAM** per app
- **1 CPU core** per app
- **Unlimited apps** (public repositories only)
- **Unlimited users** accessing your app

### Performance Considerations

The dashboard is optimized for the free tier with:
- Caching enabled (24-hour TTL for ticker data)
- Lazy loading (load data on demand)
- Configurable batch sizes (10-500 stocks)

**Recommended Settings:**
- Start with 50-100 stocks for testing
- Use alphabetical filtering to reduce dataset size
- Avoid loading 500+ stocks simultaneously

## Updating Your Deployed App

Streamlit Community Cloud automatically redeploys when you push changes to GitHub:

1. Make changes to your local code
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update dashboard"
   git push origin main
   ```
3. Streamlit detects the changes and redeploys automatically
4. Wait 1-2 minutes for redeployment to complete

## Troubleshooting

### App Won't Start

**Problem**: Deployment fails with error messages.

**Solutions**:
1. Check the logs in Streamlit Community Cloud dashboard
2. Verify all dependencies are in `requirements.txt`
3. Ensure `dashboard_app.py` is in the repository root
4. Check for syntax errors in your code

### Out of Memory Errors

**Problem**: App crashes with "Out of memory" error.

**Solutions**:
1. Reduce the "Max stocks to load" setting
2. Use alphabetical filtering before loading data
3. Clear Streamlit cache periodically
4. Consider upgrading to a paid tier for more resources

### Slow Performance

**Problem**: App loads slowly or times out.

**Solutions**:
1. Use smaller batch sizes (10-50 stocks)
2. Apply filters before loading stock data
3. Leverage caching (data is cached for 23-24 hours)
4. Avoid ML training on large datasets (>100 stocks)

### Yahoo Finance Rate Limiting

**Problem**: Stock data fails to load.

**Solutions**:
1. Reduce batch size to avoid rate limits
2. Wait a few minutes and try again
3. Use alphabetical filtering to spread requests over time

## Advanced Configuration

### Custom Domain (Paid Feature)

Streamlit Community Cloud paid tiers allow custom domains:
- Upgrade to Team or Enterprise plan
- Configure DNS settings
- Point your domain to Streamlit

### Private Apps (Paid Feature)

To restrict access to your app:
- Upgrade to Team or Enterprise plan
- Enable authentication
- Invite specific users

### Secrets Management

If you need to add API keys or secrets:
1. Go to your app settings in Streamlit Community Cloud
2. Click "Secrets"
3. Add your secrets in TOML format:
   ```toml
   [api_keys]
   openai = "sk-..."
   ```
4. Access in code: `st.secrets["api_keys"]["openai"]`

## Monitoring

### View Logs

1. Go to your app in Streamlit Community Cloud
2. Click "Manage app"
3. View real-time logs in the "Logs" tab

### Analytics

Streamlit Community Cloud provides basic analytics:
- Number of viewers
- App uptime
- Resource usage

## Support

For deployment issues:
- **Streamlit Docs**: [https://docs.streamlit.io/deploy](https://docs.streamlit.io/deploy)
- **Community Forum**: [https://discuss.streamlit.io](https://discuss.streamlit.io)
- **GitHub Issues**: Report bugs in the repository

## Cost

**Free Tier**: 
- Unlimited public apps
- 1 GB RAM per app
- Community support

**Paid Tiers** (optional):
- **Team**: $20/month - Private apps, custom domains, priority support
- **Enterprise**: Custom pricing - SSO, SLA, dedicated support

For most users, the **free tier is sufficient** for this dashboard.

---

**Happy Deploying! 🚀**
