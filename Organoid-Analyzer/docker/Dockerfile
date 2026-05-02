# -------------------------------
# Base Image
# -------------------------------
# Use a lightweight Python image to keep the container small
FROM python:3.10-slim

# -------------------------------
# Set Working Directory
# -------------------------------
# All commands will run inside /app
WORKDIR /app

# -------------------------------
# Environment Variables
# -------------------------------
# Prevent Python from writing .pyc files (cleaner container)
ENV PYTHONDONTWRITEBYTECODE=1

# Ensure logs print immediately (useful for debugging)
ENV PYTHONUNBUFFERED=1

# -------------------------------
# System Dependencies
# -------------------------------
# Install minimal OS packages required for building Python packages
RUN apt-get update && apt-get install -y \
    build-essential \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# -------------------------------
# Upgrade pip
# -------------------------------
RUN pip install --upgrade pip

# -------------------------------
# Install Python Dependencies
# -------------------------------
# Copy requirements first to leverage Docker caching
COPY requirements.txt .

# Install dependencies without caching to reduce image size
RUN pip install --no-cache-dir -r requirements.txt

# -------------------------------
# Copy Project Files
# -------------------------------
# Copy everything from your repo into the container
COPY . .

# -------------------------------
# Expose Port
# -------------------------------
# Port used by Flask / Streamlit app
EXPOSE 5000

# -------------------------------
# Default Command
# -------------------------------
# Runs your application when the container starts
# Change "app.py" if your entry point is different
CMD ["python", "app.py"]