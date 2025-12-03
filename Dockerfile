# Use a base image with Node.js and Debian
FROM node:lts-bullseye

# Set environment variables
ENV PYTHONUNBUFFERED 1
ENV PATH="/app:${PATH}"

# Install Python, pip, git, and other dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    git \
    libmagic1 \
    && rm -rf /var/lib/apt/lists/*

# Set up working directory
WORKDIR /app

# Copy the Django app
COPY . /app/django-bsv-integration

# Install Python dependencies from setup.py
RUN pip3 install -e /app/django-bsv-integration

# Create a new Django project
RUN django-admin startproject main_project /app

# Add the bsv_integration app to INSTALLED_APPS
RUN sed -i "/'django.contrib.staticfiles',/a \    'bsv_integration'," /app/main_project/settings.py

# Install bsv-mcp server
RUN npm install -g @bsv/mcp @modelcontextprotocol/server-filesystem

# Copy and run the setup script for bsv repositories
COPY setup_bsv_repos.sh .
RUN chmod +x setup_bsv_repos.sh
RUN ./setup_bsv_repos.sh "/app/bsv-clones"

# Copy the startup script
COPY start.sh .
RUN chmod +x start.sh

# Expose the Django port
EXPOSE 8000

# Set the entrypoint to the startup script
CMD ["./start.sh"]
