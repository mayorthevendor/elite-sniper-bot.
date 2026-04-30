from src.scheduler import daily_dispatch, start_scheduler, live_monitor_task
from uptime import start_uptime
import threading
import time

def main():
    print("Starting Elite Sniper Bot...")
    
    # 1. Start Uptime Server (for Render health checks)
    start_uptime()
    
    # 2. Start Live Monitoring in background
    monitor_thread = threading.Thread(target=live_monitor_task, daemon=True)
    monitor_thread.start()
    
    # 3. Start Daily Scheduler
    # Also run once at startup for testing if needed (optional)
    # daily_dispatch() 
    
    start_scheduler()

if __name__ == "__main__":
    main()
