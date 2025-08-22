# Platform Automation Setup Guide

## Quick Start

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up API Keys

Create a `.env` file in your project directory:

```env
# Printify API
PRINTIFY_API_KEY=your_printify_api_key_here
PRINTIFY_SHOP_ID=your_shop_id_here

# Etsy API
ETSY_API_KEY=your_etsy_api_key_here
ETSY_ACCESS_TOKEN=your_access_token_here
ETSY_SHOP_ID=your_shop_id_here

# Canva API
CANVA_ACCESS_TOKEN=your_canva_access_token_here
CANVA_TEAM_ID=your_team_id_here
```

### 3. Run the Automation Script

```bash
python platform-automation-scripts.py
```

## Detailed Setup Instructions

### Printify API Setup

1. **Create Printify Account**
   - Go to [printify.com](https://printify.com)
   - Sign up for a free account
   - Complete your shop setup

2. **Get API Key**
   - Log into your Printify account
   - Go to Settings → API
   - Generate a new API key
   - Copy the API key to your `.env` file

3. **Get Shop ID**
   - In your Printify dashboard, note your shop ID
   - It's usually visible in the URL: `https://printify.com/shops/{SHOP_ID}`

### Etsy API Setup

1. **Create Etsy Developer Account**
   - Go to [etsy.com/developers](https://etsy.com/developers)
   - Sign up for a developer account
   - Create a new app

2. **Get API Key**
   - In your Etsy Developer account
   - Go to Apps → Your App → API Keys
   - Copy the API key to your `.env` file

3. **Get Access Token**
   - Follow Etsy's OAuth flow
   - Use the authorization URL: `https://www.etsy.com/oauth/connect`
   - Get the access token from the callback

4. **Get Shop ID**
   - Your shop ID is in your Etsy shop URL
   - Format: `https://www.etsy.com/shop/{SHOP_NAME}`

### Canva API Setup

1. **Create Canva Developer Account**
   - Go to [canva.com/developers](https://canva.com/developers)
   - Sign up for developer access
   - Create a new app

2. **Get Access Token**
   - Follow Canva's OAuth flow
   - Get the access token from the authorization response

3. **Get Team ID**
   - In your Canva account, go to Settings
   - Find your team ID in the team settings

## Browser Automation Setup

### Install Chrome WebDriver

```bash
# Using webdriver-manager (recommended)
pip install webdriver-manager

# Or download manually from:
# https://chromedriver.chromium.org/
```

### Configure Browser Automation

The script includes browser automation for platforms without API access. To use:

```python
from platform_automation_scripts import BrowserAutomation

# Initialize browser automation
browser = BrowserAutomation(headless=False)

# Start the browser
browser.start_driver()

# Login to Etsy
browser.login_to_etsy("your_email", "your_password")

# Create listing
browser.create_etsy_listing(product_data)

# Stop the browser
browser.stop_driver()
```

## Usage Examples

### 1. Create a Complete Product Workflow

```python
from platform_automation_scripts import TShirtBusinessAutomation

# Initialize automation
automation = TShirtBusinessAutomation()

# Design data
design_data = {
    "template_id": "template_123",
    "customizations": {
        "text": "Night Owl",
        "color": "#2C3E50",
        "font": "Arial"
    },
    "image_path": "designs/night_owl_design.png"
}

# Product data
product_data = {
    "title": "Night Owl T-Shirt",
    "description": "Perfect for night shift workers",
    "price": 24.99,
    "tags": ["night shift", "owl", "funny"]
}

# Create complete workflow
success = automation.create_product_workflow(design_data, product_data)
```

### 2. Sync Inventory

```python
# Sync products between Printify and Etsy
automation.sync_inventory()
```

### 3. Generate Reports

```python
# Get business report
report = automation.generate_sales_report()
print(report)
```

## Security Best Practices

### 1. Environment Variables
Never hardcode API keys in your scripts. Always use environment variables:

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("PRINTIFY_API_KEY")
```

### 2. Secure File Storage
Store sensitive data in encrypted files or use a secure vault:

```python
# Example using cryptography
from cryptography.fernet import Fernet

def encrypt_api_key(key: str, api_key: str) -> bytes:
    f = Fernet(key)
    return f.encrypt(api_key.encode())
```

### 3. Rate Limiting
Respect API rate limits to avoid being blocked:

```python
import time

def api_call_with_rate_limit():
    # Make API call
    response = make_api_call()
    
    # Wait before next call
    time.sleep(1)  # 1 second delay
```

## Troubleshooting

### Common Issues

1. **API Key Errors**
   - Verify your API keys are correct
   - Check if keys have expired
   - Ensure you have proper permissions

2. **Rate Limiting**
   - Implement delays between API calls
   - Use exponential backoff for retries
   - Monitor your API usage

3. **Browser Automation Issues**
   - Update Chrome and ChromeDriver
   - Check for popup blockers
   - Verify element selectors are current

### Error Handling

The scripts include comprehensive error handling:

```python
try:
    result = api_call()
except requests.exceptions.RequestException as e:
    logger.error(f"API call failed: {e}")
    # Implement retry logic
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    # Handle unexpected errors
```

## Advanced Configuration

### Custom Headers

```python
# Add custom headers for API calls
headers = {
    "Authorization": f"Bearer {api_key}",
    "User-Agent": "TShirtBusinessBot/1.0",
    "Accept": "application/json"
}
```

### Proxy Configuration

```python
# Use proxy for API calls
proxies = {
    "http": "http://proxy.example.com:8080",
    "https": "https://proxy.example.com:8080"
}

response = requests.get(url, headers=headers, proxies=proxies)
```

### Logging Configuration

```python
import logging

# Configure detailed logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('automation.log'),
        logging.StreamHandler()
    ]
)
```

## Monitoring and Maintenance

### 1. Regular Health Checks

```python
def health_check():
    """Check all API connections"""
    checks = {
        "printify": automation.printify is not None,
        "etsy": automation.etsy is not None,
        "canva": automation.canva is not None
    }
    return all(checks.values())
```

### 2. Automated Reports

```python
import schedule

# Schedule daily reports
schedule.every().day.at("09:00").do(generate_daily_report)
schedule.every().week.do(generate_weekly_report)

while True:
    schedule.run_pending()
    time.sleep(60)
```

### 3. Backup Configuration

```python
import shutil
from datetime import datetime

def backup_config():
    """Backup configuration files"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    shutil.copy("config.json", f"backup/config_{timestamp}.json")
```

## Next Steps

1. **Test with Sample Data**: Start with small test runs
2. **Monitor Performance**: Track API response times and success rates
3. **Scale Gradually**: Increase automation as you become comfortable
4. **Stay Updated**: Keep track of API changes and updates

## Support Resources

- **Printify API Docs**: [docs.printify.com](https://docs.printify.com)
- **Etsy API Docs**: [developer.etsy.com](https://developer.etsy.com)
- **Canva API Docs**: [developer.canva.com](https://developer.canva.com)
- **Python Requests**: [docs.python-requests.org](https://docs.python-requests.org)
- **Selenium Docs**: [selenium-python.readthedocs.io](https://selenium-python.readthedocs.io) 