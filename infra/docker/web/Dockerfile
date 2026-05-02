FROM node:22-alpine

ENV NEXT_TELEMETRY_DISABLED=1

WORKDIR /app

RUN chown node:node /app

COPY --chown=node:node apps/web/package*.json ./

USER node

RUN npm ci

COPY --chown=node:node apps/web/ ./

RUN mkdir -p .next

EXPOSE 3000

CMD ["npm", "run", "dev"]
