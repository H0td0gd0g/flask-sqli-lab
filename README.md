# Flask & MySQL SQL Injection Lab

A Dockerized SQL Injection training lab built with Flask and MySQL.  
Practice common SQLi techniques in a safe, isolated environment.

## Features

- Authentication Bypass
- Union-based SQL Injection (Coming Soon)
- Error-based SQL Injection (Coming Soon)
- Writeup page with step-by-step explanations (Coming Soon)

## Usage

1. Clone the repository
```bash
git clone https://github.com/H0td0gd0g/flask-mysql-SQLinjection-lab.git
cd flask-mysql-SQLinjection-lab
```

2. Build and run
```bash
docker compose up --build
```

3. Access the lab
```
http://127.0.0.1:8080
```

4. Stop the lab
```bash
docker compose down
```

## Requirements

- Docker
- Docker Compose

## Tech Stack

- **Backend:** Python / Flask
- **Database:** MySQL
- **Containerization:** Docker / Docker Compose

## Disclaimer

> **⚠ This application is intentionally vulnerable.**  
> It is designed for educational purposes only.  
> Do not deploy on public networks.  
> Always bind to `127.0.0.1` to prevent external access.

## License

[MIT](LICENSE)
