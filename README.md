🛠️ Infrastructure Setup
Run these commands to prepare the Ubuntu environment for the trading engine.

1. Resource Optimization (1GB RAM)

# Create 2GB Swap to prevent OOM (Out of Memory) crashes
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

2. Dependency Installation

# Install core system packages
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv nginx -y

# Setup Python Virtual Environment
cd ~/trading_bot
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn python-oracledb pyyaml pyotp pandas pandas-ta gunicorn

🌐 Frontend Deployment (React)
Nginx serves the frontend as static files to save RAM.

1. Build the Production UI

cd ~/trading_bot/frontend
# Build the project (Ensure Swap is active before running this)
npx react-scripts build

2. Nginx Reverse Proxy Configuration

# Edit the config file
sudo nano /etc/nginx/sites-available/trading_bot
Paste the following into the file:

Nginx
server {
    listen 80;
    server_name _;

    # Serve Static React Files
    location / {
        root /home/ubuntu/trading_bot/frontend/build;
        index index.html;
        try_files $uri /index.html;
    }

    # Proxy API requests to Python FastAPI
    location /api/ {
        proxy_pass http://127.0.0.1:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
3. Activate Web Server

# Link config and set directory permissions
sudo ln -s /etc/nginx/sites-available/trading_bot /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
chmod 755 /home/ubuntu
sudo systemctl restart nginx

🐍 Backend Execution
Run the Python API as a persistent background process.

1. Start the API Service

cd ~/trading_bot
source venv/bin/activate
# Run in background using nohup
nohup uvicorn app.main:app --host 127.0.0.1 --port 8000 &

2. Monitoring & Logs

# Monitor live logs from the trading engine
tail -f nohup.out

# Check Nginx errors if the UI doesn't load
sudo tail -f /var/log/nginx/error.log
🔐 Firewall & Security
Ensure the following ports are open in the Oracle Cloud Console (Ingress Rules):

Port 80 (TCP): For Web Access.

Port 443 (TCP): If using SSL/HTTPS later.

Why these specific steps?
Stateless UI: By using Nginx to serve the build folder, your UI takes up less than 20MB of RAM.

Persistent Sessions: The Python backend is designed to hold your 5Paisa session in memory so that the "Connect" button only needs to be clicked once.

Database Safety: All logging is routed to Oracle ADB, ensuring that if the VM crashes, your trade history is safe.
