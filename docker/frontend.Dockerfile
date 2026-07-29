FROM node:20-alpine
WORKDIR /app
COPY frontend /app/frontend
WORKDIR /app/frontend
RUN npm install
RUN npm run build
EXPOSE 3000
CMD ["npm", "run", "start"]
