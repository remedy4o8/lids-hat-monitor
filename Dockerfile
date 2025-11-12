FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    wget curl unzip gnupg ca-certificates fonts-liberation libnss3 libxss1 libxshmfence1 \
    libasound2 libatk-bridge2.0-0 libatk1.0-0 libgtk-3-0 libx11-xcb1 libxcomposite1 \
    libxdamage1 libxrandr2 libxkbcommon0 libpangocairo-1.0-0 libpango-1.0-0 libcairo2 \
    && rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y bash wget curl unzip \
    && bash -c '\
    CHROME_VERSION=$(curl -sS https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE); \
    mkdir -p /opt/chrome; \
    wget -q https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chrome-linux64.zip; \
    unzip chrome-linux64.zip -d /opt/chrome; \
    ln -s /opt/chrome/chrome-linux64/chrome /usr/bin/google-chrome; \
    wget -q https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chromedriver-linux64.zip; \
    unzip chromedriver-linux64.zip -d /usr/local/bin; \
    chmod +x /usr/local/bin/chromedriver; \
    rm -rf /var/lib/apt/lists/* *.zip; \
    echo "? Installed Chrome ${CHROME_VERSION}"'


WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY lids_monitor.py .

CMD ["python", "lids_monitor.py"]
