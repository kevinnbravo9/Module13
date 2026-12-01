# FastAPI Calculator – Module 13

## Project Description

This project continues my FastAPI Calculator application from
previous modules. In Module 13, I focused on integrating JWT
authentication with a frontend interface, allowing users to
register, log in, access a protected dashboard, and save
calculations to a PostgreSQL database.

The application builds on the authentication, database,
polymorphism, and calculation API features developed in
previous assignments.

## GitHub Repository

https://github.com/kevinnbravo9/Module13

## Docker Hub

https://hub.docker.com/r/kevinbravor99/fastapi-calculator-module13

Docker image:

`kevinbravor99/fastapi-calculator-module13:latest`

## Technologies Used

- Python
- FastAPI and Uvicorn
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT authentication
- Argon2 password hashing with pwdlib
- HTML, CSS, and JavaScript
- Jinja2 templates
- Pytest and pytest-cov
- Playwright
- Docker and Docker Compose
- GitHub Actions
- Trivy security scanning

## Module 13 Features

### User Registration

Users can create an account through the registration page.

The registration form includes:

- Username
- Email address
- Password
- Password confirmation
- Client-side and server-side validation
- Success and error messages

Passwords are securely hashed using Argon2 before being
stored in the database.

### User Login and JWT Authentication

Registered users can log in using their email address
and password.

Successful authentication returns a JWT access token.
The frontend stores the token in sessionStorage and
includes it in the Authorization header when accessing
protected API endpoints.

Invalid credentials return an appropriate error message.

### Protected Dashboard

Authenticated users can access a dashboard that displays
the number of saved calculations associated with their account.

Users without an access token are redirected to the login page.
Protected API endpoints reject unauthorized requests with
HTTP 401.

### Calculator Integration

The calculator supports four basic operations:

- Addition
- Subtraction
- Multiplication
- Division

Authenticated calculations are submitted to the protected
calculation API and saved in PostgreSQL.

Users can return to the dashboard to view their updated
number of saved calculations.

The application also supports input validation and
division-by-zero protection.

### Logout

The logout functionality removes the JWT access token from
sessionStorage and redirects the user to the login page.

Subsequent protected API requests without a valid token
are rejected.

## Frontend Pages

| Page | URL | Description |
|---|---|---|
| Home | `/` | Calculator interface |
| Register | `/register` | User registration |
| Login | `/login` | User authentication |
| Dashboard | `/dashboard` | Authenticated account dashboard |
| API Documentation | `/docs` | Interactive Swagger documentation |

## Authentication Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate and receive a JWT |

## Calculation BREAD Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/calculations` | Create a calculation |
| GET | `/calculations` | Browse user calculations |
| GET | `/calculations/{id}` | Read a calculation |
| PUT | `/calculations/{id}` | Edit a calculation |
| DELETE | `/calculations/{id}` | Delete a calculation |

Calculations are associated with authenticated users.
Users cannot access or modify calculations belonging
to other accounts.

## Previous Module Features

### PostgreSQL Integration

The application uses PostgreSQL and SQLAlchemy to store
users and calculations.

Database relationships associate each calculation with
the user who created it.

### Secure User Management

Passwords are hashed using Argon2 through pwdlib.
The application validates user information and prevents
duplicate usernames and email addresses.

User response schemas exclude password hashes.

### Polymorphic Calculations

The Calculation model supports four subclasses:

- Addition
- Subtraction
- Multiplication
- Division

Each subclass implements its own get_result() method.

The Factory Pattern is implemented through
Calculation.create(), which selects the appropriate
calculation subclass based on the requested operation.

### Pydantic Validation

Pydantic schemas validate user information and
calculation data.

Validation includes:

- Valid email addresses
- Minimum password length
- Password confirmation
- Supported calculation types
- At least two input numbers
- Finite numeric values
- Division-by-zero prevention

## Running the Application Locally

Clone the repository:

```bash
git clone -b module13 https://github.com/kevinnbravo9/Module13.git
cd Module13
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the following environment variables in a
local .env file:

- DATABASE_URL
- TEST_DATABASE_URL
- JWT_SECRET_KEY

Use separate PostgreSQL databases for development
and integration testing.

Generate a secure JWT secret using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Do not commit the .env file or expose private credentials.

Initialize database tables:

```bash
python -c "from app.database import engine; from app.models import Base; Base.metadata.create_all(engine)"
```

Start the application:

```bash
uvicorn main:app --reload
```

Application:

http://localhost:8000

API documentation:

http://localhost:8000/docs

## Running with Docker Compose

Configure JWT_SECRET_KEY in the local .env file.

Start the application and PostgreSQL services:

```bash
docker compose up --build -d
```

Open the application:

http://localhost:8013

API documentation:

http://localhost:8013/docs

Stop the services:

```bash
docker compose down
```

The PostgreSQL Docker volume preserves database records
between container restarts.

## Manual Testing

The following functionality was manually verified:

- Successful user registration
- Successful login
- Invalid login credentials
- Authenticated dashboard access
- Calculator operations
- PostgreSQL calculation persistence
- Updated saved calculation count
- Logout and token removal
- Unauthorized API requests returning HTTP 401

Two example calculations were successfully saved
and verified in PostgreSQL:

| Operation | Inputs | Result |
|---|---|---|
| Addition | 20, 30 | 50 |
| Addition | 4, 3 | 7 |

The dashboard correctly displayed two saved calculations.

## Automated Testing

The project includes unit, integration, and end-to-end tests.

### Unit and Integration Tests

```bash
python -m pytest tests/unit tests/integration --cov=app --cov-report=term-missing -v
```

Local results:

- 88 tests passed
- 94% backend code coverage

### End-to-End Tests

Install Playwright Chromium:

```bash
playwright install chromium
```

Start the application on port 8000 using a dedicated
testing database before running the browser tests.

```bash
python -m pytest tests/e2e --no-cov -v
```

The eight Playwright tests cover:

1. Calculator addition
2. Successful user registration
3. Successful login and authenticated dashboard
4. Short password registration validation
5. Incorrect password login
6. Dashboard authentication requirements
7. Authenticated calculation persistence
8. Logout and protected dashboard access

All eight end-to-end tests passed through GitHub Actions.

## Test Results

| Testing Category | Result |
|---|---|
| Unit and integration tests | 88 passed |
| Playwright end-to-end tests | 8 passed |
| Total automated tests | 96 passed |
| Backend code coverage | 94% |
| Trivy security scan | Passed |
| Docker Hub deployment | Successful |

## GitHub Actions CI/CD

The automated CI/CD workflow includes three jobs:

1. Test: Runs unit, integration, and Playwright
   end-to-end tests using PostgreSQL.
2. Security: Builds the Docker image and scans it
   using Trivy.
3. Deploy: Publishes the Docker image to Docker Hub
   after the required jobs succeed.

All three jobs completed successfully.

GitHub Actions:

https://github.com/kevinnbravo9/Module13/actions

Docker Hub credentials are stored securely using
GitHub Actions repository secrets.

## Docker Hub Deployment

The published image is available at:

https://hub.docker.com/r/kevinbravor99/fastapi-calculator-module13

Pull the published image:

```bash
docker pull --platform linux/amd64 kevinbravor99/fastapi-calculator-module13:latest
```

The CI/CD workflow publishes both a latest tag and
a commit-specific tag.

Both tags were verified on Docker Hub following
successful deployment.

## Conclusion

Module 13 helped me understand how JWT authentication
works with a frontend application. I learned how to
connect registration and login forms to backend API
endpoints, manage authentication tokens, and protect
user-specific information.

I also connected the calculator interface to PostgreSQL
so authenticated users can save their calculations.

Using Playwright helped me understand how automated
browser testing can verify the complete user experience.
This module builds on the database, security, testing,
and CI/CD concepts developed throughout the semester.

## Course Information

NJIT – IS601 Web Systems Development

Module 13
