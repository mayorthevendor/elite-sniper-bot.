"Elite Sniper" 2-odds betting tips via email. It scans top-tier football, basketball, and tennis fixtures, applies a 90% confidence filter, and dispatches alerts to `mayorprediction@gmail.com`. Additionally, it includes a live alert system for in-play opportunities.

## Features

*   **Daily Dispatch:** Every morning at 8:00 AM (local league time), the bot scans fixtures and selects two legs to achieve 2.00+ odds.
    *   **Football:** Focuses on Over 1.5 Goals (high-scoring leagues) or Double Chance for heavy favorites.
    *   **Basketball:** Focuses on Over/Under Game Totals (NBA/EuroLeague).
    *   **Tennis:** Focuses on Over 8.5/9.5 Games in the 1st Set (ATP/WTA).
    *   **90% Confidence Filter:** Only dispatches if historical data and live form indicate 90%+ confidence. Otherwise, a "standby" email is sent.
*   **Email Delivery:** Formatted email alerts are sent to `mayorprediction@gmail.com` with detailed game information, odds, confidence level, and a short rationale.
*   **Live Alerts:** 
    *   **1st Half Goal Alert:** Triggers for 0-0 at 15' + 4 corners + 3 shots on target.
    *   **Late Banker:** Triggers for 0-0 at 60' + 8 corners + 5 shots on target.
*   **API Optimization:** Designed to operate within a 100 API requests/day limit per sport.
*   **Deployment Ready:** Configured for easy deployment on Render (Free Tier) and synchronization with GitHub.
*   **Uptime Script:** Includes a simple web server to keep the bot running 24/7 on platforms like Render.

## Project Structure

```
elite-sniper-bot/
├── src/
│   ├── __init__.py
│   ├── config.py            # Configuration and environment variables
│   ├── models/              # Data structures for games and odds (placeholder)
│   ├── services/
│   │   ├── sports_api.py    # Wrapper for API-Sports (Football, Basketball, Tennis)
│   │   ├── email_service.py # Email dispatcher using Brevo
│   │   └── analyzer.py      # Selection logic and confidence filtering
│   └── utils/               # Utility functions (e.g., logger, helpers)
│       ├── logger.py        # Logging setup (placeholder)
│       └── helpers.py       # General helper functions (placeholder)
├── tests/                   # Unit tests for core logic (placeholder)
├── .env.example             # Template for API keys
├── requirements.txt         # Python dependencies
├── Procfile                 # Render deployment configuration
├── README.md                # Project documentation
├── main.py                  # Entry point for the service
└── uptime.py                # Simple HTTP server for health checks
```

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd elite-sniper-bot
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables:**
    Create a `.env` file in the root directory based on `.env.example` and fill in your API keys and email settings.
    
    ```dotenv
    FOOTBALL_API_KEY=YOUR_FOOTBALL_API_KEY
    BASKETBALL_API_KEY=YOUR_BASKETBALL_API_KEY
    TENNIS_API_KEY=YOUR_TENNIS_API_KEY
    BREVO_API_KEY=YOUR_BREVO_API_KEY
    SENDER_EMAIL=your_email@example.com
    RECIPIENT_EMAIL=mayorprediction@gmail.com
    TIMEZONE=UTC # e.g., Europe/London, America/New_York
    PORT=8080
    ```

    *   **API-Sports:** Obtain API keys for Football, Basketball, and Tennis from [API-Sports](https://api-sports.io/).
    *   **Brevo:** Obtain an API key from [Brevo](https://www.brevo.com/) for email sending.

4.  **Run Locally (for testing):**
    ```bash
    python main.py
    ```

## Deployment on Render (Free Tier)

1.  **Create a new Web Service on Render:**
    *   Connect your GitHub repository.
    *   **Build Command:** `pip install -r requirements.txt`
    *   **Start Command:** `python main.py`
    *   Ensure your environment variables (from `.env`) are added to Render's environment settings.
    *   Render will automatically use the `Procfile` to determine the web service type.

2.  **Uptime:** The `uptime.py` script runs a simple Flask server that responds to health checks, preventing the Render service from sleeping (which is common on free tiers).

## How it Works

### Daily Dispatcher

1.  **Scheduling:** The `scheduler.py` module uses `python-schedule` to trigger the `daily_dispatch` function every day at 8:00 AM.
2.  **Data Fetching:** `sports_api.py` retrieves fixtures and odds for the specified sports using the API-Sports APIs.
3.  **Analysis & Selection:** `analyzer.py` applies the selection criteria (e.g., Over 1.5 Goals, Over/Under Totals) and attempts to combine two legs to achieve 2.00+ odds.
4.  **Confidence Filter:** A simulated 90% confidence filter (in `analyzer.py`) determines if the selected tips are viable. In a production environment, this would involve more sophisticated historical data analysis.
5.  **Emailing:** `email_service.py` sends a formatted email with the tips or a standby message using the Brevo API.

### Live Alert System

1.  **Monitoring:** The `live_monitor.py` module continuously checks live football matches for specific conditions (1st Half Goal Alert, Late Banker).
2.  **Real-time Data:** It uses `sports_api.py` to fetch live statistics for ongoing games.
3.  **Alerting:** If conditions are met, `email_service.py` dispatches an immediate email alert.

## Future Enhancements

*   Implement robust historical data analysis for the 90% confidence filter.
*   Expand to more sports and betting markets.
*   Add a web interface for configuration and monitoring.
*   Integrate with a database to store historical data and predictions.

## Author

Manus AI
