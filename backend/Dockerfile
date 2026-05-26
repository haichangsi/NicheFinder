# backend/Dockerfile
# Utilizing the slim variant of Python 3.12 to minimize the container attack surface
# and reduce the overall image footprint while maintaining necessary build tools.
FROM python:3.12-slim

# Establish the working directory within the container
WORKDIR /app

# The watchdog library, utilizing the watchmedo utility, is often required for 
# robust hot-reloading in containerized Python environments.
# To install complex dependencies, system-level build essentials may be required.
RUN apt-get update && apt-get install -y --no-install-recommends gcc python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements manifest to leverage Docker layer caching.
# This ensures that pip install is only executed when dependencies actually change.
COPY requirements.txt .

# Install dependencies without utilizing the pip cache to keep the image lean.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the remaining application source code into the container.
COPY . .

# Expose port 5000, which is the standard default for WSGI servers like Flask.
EXPOSE 5000

# Execute the Flask development server. The --host=0.0.0.0 flag is critical;
# it binds the server to all network interfaces, allowing it to accept connections
# originating from outside the container (e.g., from the React container).
CMD ["flask", "run", "--host=0.0.0.0"]
