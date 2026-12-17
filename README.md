# F1 Management System

## Project Overview

The F1 Management System is a Python-based application designed to manage a Formula 1 racing team.

The application allows users to create and manage teams, register drivers, manage cars, monitor car components and update driver championship points.

It uses Object-Oriented Programming (OOP), SQLite for data persistence, Streamlit for the graphical user interface and Pytest for automated testing.

## Features

- Create and manage Formula 1 teams.
- Register up to two drivers per team.
- Store driver names, racing numbers and points.
- Add and manage team cars.
- Add car components such as engines, brakes and tyres.
- Monitor component conditions.
- Replace damaged components.
- Check whether a car is ready to race.
- Store information in an SQLite database.
- View and manage information through a Streamlit dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| SQLite | Database and persistent storage |
| Streamlit | User interface and dashboard |
| Pytest | Automated testing |
| Git and GitHub | Version control and project hosting |

## Project Architecture

The project follows a layered structure to separate the user interface, business logic, data management and testing.

```text
F1-PROJECT/
│
├── assets/
│   └── f1_car_visual.png
│
├── docs/
│   └── architecture.png
│
├── src/
│   ├── models/
│   │   ├── driver.py
│   │   ├── component.py
│   │   ├── car.py
│   │   └── f1_team.py
│   │
│   ├── services/
│   │   └── f1_team_service.py
│   │
│   ├── database/
│   │   └── database.py
│   │
│   └── ui/
│       ├── __init__.py
│       └── app.py
│
├── tests/
│   ├── test_driver.py
│   ├── test_component.py
│   ├── test_car.py
│   ├── test_f1_team.py
│   ├── test_database.py
│   └── test_f1_team_service.py
│
├── f1_management.db
├── .gitignore
├── README.md
└── requirements.txt
```

## Object-Oriented Programming

The project uses several OOP principles:

### 1. Classes and Objects

The application uses classes to represent the main elements of a Formula 1 team:

- `Driver` – Represents a racing driver.
- `Component` – Represents an individual car component.
- `Car` – Represents a team car.
- `F1Team` – Represents a Formula 1 team.

### 2. Encapsulation

Encapsulation is implemented by protecting important attributes from direct modification.

For example, driver points are stored in a private attribute and updated through a dedicated method.

### 3. Composition

Composition is used to build relationships between objects.

- A team contains drivers and cars.
- A car contains components.

This allows the system to represent the relationships between real-world Formula 1 entities.

## Service Layer

The `F1TeamService` class manages the main application operations.

It connects the model classes with the database and handles operations such as:

- Adding drivers.
- Updating driver points.
- Adding cars.
- Adding components.
- Replacing components.
- Checking car readiness.
- Retrieving stored team information.

## Database

The application uses SQLite to store information.

The database contains four main tables:

- `teams`
- `drivers`
- `cars`
- `components`

Foreign keys establish relationships between the tables, while constraints help prevent duplicate records.

The database allows information to remain available after the application is restarted.

## User Interface

The application uses Streamlit to provide an interactive dashboard.

The interface includes:

- Dashboard
- Team management
- Driver management
- Car management
- Component management
- Analytics

The dashboard displays information retrieved from the application's models and database.

## Testing

Pytest is used to test the application's functionality.

The tests cover:

- Object creation.
- Input validation.
- Driver point updates.
- Component condition checks.
- Car readiness.
- Team management.
- Database operations.
- Service layer operations.

Run the tests using:

```bash
python -m pytest -v
```

## Installation and Setup

### Requirements

- Python 3.13 or a compatible Python version.
- pip.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/THEOLUTHER/F1-PROJECT.git
```

### 2. Enter the project directory

```bash
cd F1-PROJECT
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run src/ui/app.py
```

Streamlit will provide a local URL where the application can be accessed through a web browser.

### 5. Run the tests

```bash
python -m pytest -v
```

## Author

**Theophilus Shampongo**

F1 Management System – Python Project.

## Code Quality

The project was analysed using Pylint.

- **Pylint score:** 8.86/10
- **Testing framework:** Pytest
- **Total tests passed:** 36

### Pylint Score

![Pylint Score](docs/pylint_score.png)
