FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package.json package-lock.json* ./

# Install dependencies
RUN npm install

# Copy application
COPY . .

# Build
RUN npm run build

# Expose port
EXPOSE 3000

# Run application
ENV VITE_API_URL=http://localhost:8000/api/v1
CMD ["npm", "run", "dev"]
