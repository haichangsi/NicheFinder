# frontend/Dockerfile
# Utilizing Node.js version 22 on the Alpine Linux distribution.
# Alpine provides a highly secure, minimalist environment, drastically reducing image size.
FROM node:22-alpine

# Define the working directory for the application
WORKDIR /app

# The package.json and package-lock.json files are copied prior to the source code.
# This exploits Docker's layer caching; the 'npm install' command will only execute
# if these specific files are modified, saving significant time during subsequent builds.
COPY package*.json ./

# Execute the installation of React, Vite, and associated dependencies
RUN npm install

# Copy the entirety of the frontend application code into the container.
COPY . .

# Expose port 5173, the standard port utilized by the Vite development server.
EXPOSE 5173

# Execute the development server command as defined in package.json
CMD ["npm", "run", "dev"]
