FROM python:3.12-alpine
WORKDIR /app

RUN apk add --no-cache openssl

COPY server.py .
COPY rsa_cracker.py .

EXPOSE 4443
CMD ["sh", "-c", "echo 'Container running. Connect via terminal to execute lab steps.' && sleep infinity"]
