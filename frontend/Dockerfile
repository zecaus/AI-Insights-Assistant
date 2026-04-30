FROM node:20-alpine

WORKDIR /app

# Install dependencies
COPY package*.json ./
RUN npm install

# Copy application code
COPY . .

# Build the app
RUN npm run build

# Expose port
EXPOSE 5173

# Run the preview server (Vite)
CMD ["npm", "run", "dev", "--", "--host"]
