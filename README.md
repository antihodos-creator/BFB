# Binance Futures Analytics Bot

This bot analyzes Binance Futures trading pairs and sends "Long" or "Short" signals to a Telegram channel when certain technical conditions are met.

## Features

- **Technical Analysis**: Uses RSI, MACD, Bollinger Bands, EMA, and ATR for signal generation.
- **Whale Detection**: Analyzes recent trades for unusually large volumes.
- **Web Interface**: Easy configuration of Telegram settings, profit targets, and confidence thresholds.
- **No Binance API Key Required**: Uses public endpoints for data gathering.
- **Telegram Integration**: Supports 2FA and secure session management.

## Installation Instructions

### Prerequisites
- Python 3.8 or higher
- `pip` (Python package installer)

### Automatic Installation (Linux/macOS)
1. Open a terminal.
2. Navigate to the project directory.
3. Make the installation script executable:
   ```bash
   chmod +x install.sh
   ```
4. Run the installation script:
   ```bash
   ./install.sh
   ```
   This will install all dependencies and build a standalone executable in the `dist/` folder.

### Manual Installation
1. Install the required Python packages:
   ```bash
   pip install pandas pandas-ta flask requests telethon numpy
   ```
2. (Optional) Install `pyinstaller` if you want to build the executable:
   ```bash
   pip install pyinstaller
   ```

## Usage

### Running the Bot
You can run the bot directly using Python:
```bash
python3 main.py
```
Or use the compiled executable (after running `install.sh`):
```bash
./dist/binance_bot
```

### Configuration
1. Open your web browser and go to `http://localhost:5000`.
2. **Telegram Settings**:
   - Enter your `API ID` and `API Hash` (obtainable from [my.telegram.org](https://my.telegram.org)).
   - Enter your `Phone Number` in international format (e.g., `+1234567890`).
   - Click **Request Code**.
   - Check your Telegram app for the confirmation code.
   - Enter the `Confirmation Code` and your `2FA Password` (if enabled) in the web interface.
   - Click **Verify Code**.
3. **Bot Settings**:
   - Set the **Minimum Profit (%)** (e.g., 35.0).
   - Set the **Confidence Threshold (%)** (e.g., 70).
   - Enter the **Telegram Channel ID** where signals should be sent.
4. Click **Start Bot** to begin scanning.

### Statistics
The second tab in the web interface displays live statistics, including the number of signals sent and the last signal generated.

## Signal Format
Signals are sent in the following format:
```
SYMBOL
Leverage: 25x
Direction: LONG/SHORT
ENTRY: 0.00000 (optimal entry zone with a 120-second time buffer to enter)
TARGETS: 0.00000/0.00000
STOP LOSS: 0.00000
```

## Testing
To run the automated test suite:
```bash
export PYTHONPATH=$PYTHONPATH:.
pytest
```
