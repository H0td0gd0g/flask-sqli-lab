# Flask & MySQL SQL Injection Lab

A Dockerized SQL Injection training lab built with Flask and MySQL.  
Practice common SQLi techniques in a safe, isolated environment.

## Features

- Authentication Bypass
- Union-based SQL Injection
- Error-based SQL Injection
- Writeup page with step-by-step explanations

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

## Project Structure

```
flask-mysql-SQLinjection-lab/
├── docker-compose.yml
├── web/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── run.py
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── routes.py
│   └── templates/
│       ├── index.html
│       ├── login.html
│       ├── dashboard.html
│       ├── search.html
│       └── writeup.html
└── db/
    ├── Dockerfile
    └── init.sql
```

## Challenges

### Level 1: Authentication Bypass

Bypass the login form using SQL Injection.

```
Target: /login
Method: POST
```

### Level 2: Union-based SQLi

Extract data from the database through the search page.

```
Target: /search
Method: GET
```

### Level 3: Error-based SQLi

Leak database information through error messages.

```
Target: /login or /search
```

## Example Payloads

### Authentication Bypass
```
Username: ' OR '1'='1' -- 
Password: (anything)
```

### Union-based (Search)
```
/search?q=' UNION SELECT username, password FROM users -- 
```

### Error-based
```
Username: ' AND extractvalue(1, concat(0x7e, (SELECT version()))) -- 
```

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
