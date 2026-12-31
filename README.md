# ReliefRoot

> **Track the plant. Track the profile. Track the relief.**

ReliefRoot is an open-source full-stack application designed to help users
understand how different cannabis cultivars, cannabinoid profiles, terpene
profiles, growing methods, and consumption methods relate to their personal
experiences.

Whether cannabis is purchased or home-grown, ReliefRoot provides a structured
way to collect data, identify patterns, and make informed decisions based on
real usage history.

---

## Table of Contents

- [Mission](#mission)
- [Vision](#vision)
- [Current Development Status](#current-development-status)
- [Technology Stack](#technology-stack)
- [Architecture](#architecture)
- [Repository Structure](#repository-structure)
- [API Endpoint Reference](#api-endpoint-reference)
- [Authentication and Security](#authentication-and-security)
- [Python Database CLI](#python-database-cli)
- [Local Development Setup](#local-development-setup)
- [Testing and Continuous Integration](#testing-and-continuous-integration)
- [Project Documentation](#project-documentation)

---

## Mission

ReliefRoot exists to answer one question:

> **"What works best for me, and why?"**

Rather than relying on anecdotal recommendations, ReliefRoot aims to organize
cultivation, laboratory, and session data into meaningful insights that users
can explore over time.

---

## Vision

ReliefRoot is being developed as a personal analytics platform capable of
tracking the complete lifecycle of cannabis use, from cultivation to
consumption.

Long-term goals include:

- Cultivation tracking
- Cultivar database
- Breeder information
- Cannabinoid profiles
- Terpene profiles
- COA (Certificate of Analysis) data
- Session tracking
- Personal effect tracking
- Community analytics
- Data-driven recommendations
- Trend visualization
- Grow journals

---

## Current Development Status

**Project Phase:** Sprint 1 — Backend Development & API Stabilization

ReliefRoot has established its backend database and API foundation.
Current development focuses on backend reliability, security,
automated testing, developer tooling, and preparation for frontend
development.

### Completed

#### Project Foundation

- Professional monorepo and repository structure
- Development standards and documentation architecture
- Git workflow and GitHub Actions CI
- ESLint, Prettier, Husky, and lint-staged configuration

#### Database

- Dockerized PostgreSQL 16 development database
- Localhost-restricted database network access
- Prisma 7 configuration and migration workflow
- Organization-centered relational data model
- Global cultivar reference model
- Product and consumption session tracking
- Metric and effect analytics models
- Metric and effect categorization
- Prisma seed workflow
- Default Metric and Effect reference data

#### Backend API

- Reusable Prisma Client
- Express routing and global error handling
- Versioned REST API (`/api/v1`)
- Health check endpoint
- Metric and Effect reference endpoints
- Cultivar CRUD endpoints
- Product CRUD endpoints
- Consumption session CRUD endpoints
- Organization retrieval and update endpoints

#### Authentication and Security

- User registration and login
- Argon2 password hashing
- PostgreSQL-backed session authentication
- Authentication and authorization middleware
- Role-based cultivar write permissions
- Organization-scoped data access
- Request payload validation
- Username normalization and duplicate detection

#### Testing and Continuous Integration

- Automated HTTP integration regression tests
- Authentication and authorization coverage
- Request payload validation coverage
- Organization isolation coverage
- Automated Prisma generation and validation
- Automated linting and formatting checks
- Automated TypeScript compilation
- GitHub Actions CI using Node.js 22

#### Developer Tooling

- Python-based PostgreSQL database CLI
- Database table discovery
- Database record inspection
- Database record searching
- Database statistics

### Current Focus

- Backend reliability and error-handling improvements
- Authentication session migration management
- Product deletion conflict handling
- CI dependency security review
- Python CLI usability and input validation
- Development documentation updates
- Preparation for frontend development

Active and completed development tasks are maintained in
[TODO.md](TODO.md).

---

## Technology Stack

### Backend

| Technology        | Purpose                                   |
| ----------------- | ----------------------------------------- |
| Node.js 22        | Server-side JavaScript runtime            |
| TypeScript        | Static typing and application development |
| Express 5         | REST API framework                        |
| Prisma 7          | Type-safe ORM and database migrations     |
| PostgreSQL 16     | Relational database                       |
| Argon2            | Secure password hashing                   |
| Express Session   | Server-side session management            |
| connect-pg-simple | PostgreSQL-backed session storage         |

### Developer Tooling

| Technology     | Purpose                                  |
| -------------- | ---------------------------------------- |
| Python         | Database CLI development                 |
| Psycopg 3      | PostgreSQL connectivity from Python      |
| python-dotenv  | Python environment configuration         |
| Docker         | Containerized development infrastructure |
| Docker Compose | Container orchestration                  |
| Postman        | Manual API testing and validation        |

### Code Quality and Automation

| Technology          | Purpose                               |
| ------------------- | ------------------------------------- |
| ESLint              | Static code analysis                  |
| Prettier            | Consistent code formatting            |
| Husky               | Git hook management                   |
| lint-staged         | Pre-commit validation of staged files |
| Node.js Test Runner | Automated backend regression testing  |
| tsx                 | TypeScript execution                  |
| GitHub Actions      | Continuous integration                |
| Git                 | Version control                       |

### Frontend

Frontend development is planned for a future development phase.
The repository currently maintains a dedicated application scaffold
under `apps/web/`.

---

## Architecture

ReliefRoot follows a backend-first, modular monorepo architecture
designed to separate application logic, database infrastructure,
developer tooling, and shared resources.

### Backend Architecture

The backend implements a layered REST API using Express and TypeScript.
Each layer maintains a distinct responsibility to improve maintainability,
testability, and separation of concerns.

| Layer       | Responsibility                                                |
| ----------- | ------------------------------------------------------------- |
| Routes      | Define API endpoints and middleware execution                 |
| Middleware  | Authentication, authorization, validation, and error handling |
| Controllers | Process HTTP requests and coordinate responses                |
| Services    | Implement business logic and database operations              |
| Prisma      | Provide type-safe database access                             |
| PostgreSQL  | Persist application and authentication session data           |

### API Request Lifecycle

```text
Client
  |
  v
Express Router
  |
  v
Middleware
  |
  v
Controller
  |
  v
Service
  |
  v
Prisma Client
  |
  v
PostgreSQL
```

### Database Architecture

ReliefRoot uses an organization-centered relational data model
backed by PostgreSQL and Prisma.

Organization-scoped resources are isolated through authenticated
application logic, while global reference data provides standardized
information across organizations.

The relational model establishes a foundation for future analytics,
cultivation tracking, and data-driven insights.

![ReliefRoot Prisma schema](docs/screenshots/2026-08-31-01-prisma-schema-overview.png)

### Seeded Metrics

- The default metric reference data provides standardized measurements for comparing session outcomes across physical, mental, mood, sleep, energy, and digestive categories.

![ReliefRoot seeded metrics](docs/screenshots/2026-08-31-02-prisma-metrics-seed.png)

### Seeded Effects

- The default effect reference data captures common positive, cognitive, social, physical, and negative outcomes reported during a session.

![ReliefRoot seeded effects](docs/screenshots/2026-08-31-03-prisma-effects-seed.png)

### Current Database Relationships

The database separates organization-scoped application data from
globally shared reference data.

#### Organization-Scoped Data

```text
Organization
├── User
├── Product
│   └── Session (associated sessions)
└── Session
    ├── SessionMetric
    └── SessionEffect
```

#### Global Reference Data

```text
Cultivar
└── Product (optional cultivar reference)

Metric
└── SessionMetric

Effect
└── SessionEffect
```

Products reference cultivars, while session metrics and session effects
reference standardized global definitions.

This separation supports consistent analytics across organizations
while maintaining organization-level data isolation through the API.

For additional database documentation, see
[Database Documentation](docs/database/README.md).

### Repository Structure

```text
ReliefRoot/
├── .github/
│   └── workflows/          # Continuous integration
├── .husky/                 # Git hooks
│
├── apps/
│   ├── api/
│   │   ├── src/
│   │   │   ├── config/
│   │   │   ├── controllers/
│   │   │   ├── generated/
│   │   │   ├── lib/
│   │   │   ├── middleware/
│   │   │   ├── models/
│   │   │   ├── routes/
│   │   │   ├── services/
│   │   │   ├── types/
│   │   │   ├── utils/
│   │   │   ├── app.ts
│   │   │   └── index.ts
│   │   ├── tests/
│   │   ├── package.json
│   │   └── tsconfig.api.json
│   │
│   └── web/                # Future frontend application
│
├── database/
│   ├── prisma/
│   │   ├── migrations/
│   │   ├── schema.prisma
│   │   └── seed.ts
│   ├── seeds/
│   ├── sql/
│   └── README.md
│
├── docker/                 # Container infrastructure
├── docs/                   # Project documentation
├── packages/               # Reserved for shared packages
├── scripts/                # Development automation
│
├── tools/
│   └── db-cli/
│       ├── tests/
│       ├── main.py
│       └── requirements.txt
│
├── .editorconfig
├── .env.example
├── .gitignore
├── .prettierignore
├── .prettierrc
├── eslint.config.mjs
├── package.json
├── package-lock.json
├── prisma.config.ts
├── tsconfig.base.json
├── TODO.md
└── README.md
```

The repository is organized around separation of concerns,
allowing the backend API, frontend application, database
infrastructure, and developer tooling to evolve independently.

---

## API Endpoint Reference

ReliefRoot exposes a versioned REST API under the `/api/v1` base path.

The API separates public reference data from authenticated,
organization-scoped resources.

### System

| Method | Endpoint  | Description      | Access |
| ------ | --------- | ---------------- | ------ |
| GET    | `/health` | API health check | Public |

### Authentication

| Method | Endpoint         | Description                                  | Access        |
| ------ | ---------------- | -------------------------------------------- | ------------- |
| POST   | `/auth/register` | Register a user and organization             | Public        |
| POST   | `/auth/login`    | Authenticate a user                          | Public        |
| POST   | `/auth/logout`   | Terminate the current authentication session | Authenticated |
| GET    | `/auth/me`       | Retrieve the authenticated user              | Authenticated |

### Organizations

| Method | Endpoint             | Description                       | Access        |
| ------ | -------------------- | --------------------------------- | ------------- |
| GET    | `/organizations`     | Retrieve accessible organizations | Authenticated |
| GET    | `/organizations/:id` | Retrieve an organization          | Authenticated |
| PATCH  | `/organizations/:id` | Update an organization            | Authorized    |

### Cultivars

| Method | Endpoint         | Description         | Access |
| ------ | ---------------- | ------------------- | ------ |
| GET    | `/cultivars`     | Retrieve cultivars  | Public |
| GET    | `/cultivars/:id` | Retrieve a cultivar | Public |
| POST   | `/cultivars`     | Create a cultivar   | Admin  |
| PATCH  | `/cultivars/:id` | Update a cultivar   | Admin  |
| DELETE | `/cultivars/:id` | Delete a cultivar   | Admin  |

### Products

| Method | Endpoint        | Description                    | Access        |
| ------ | --------------- | ------------------------------ | ------------- |
| GET    | `/products`     | Retrieve organization products | Authenticated |
| GET    | `/products/:id` | Retrieve a product             | Authenticated |
| POST   | `/products`     | Create a product               | Authenticated |
| PATCH  | `/products/:id` | Update a product               | Authenticated |
| DELETE | `/products/:id` | Delete a product               | Authenticated |

### Consumption Sessions

| Method | Endpoint        | Description                    | Access        |
| ------ | --------------- | ------------------------------ | ------------- |
| GET    | `/sessions`     | Retrieve consumption sessions  | Authenticated |
| GET    | `/sessions/:id` | Retrieve a consumption session | Authenticated |
| POST   | `/sessions`     | Create a consumption session   | Authenticated |
| PATCH  | `/sessions/:id` | Update a consumption session   | Authenticated |
| DELETE | `/sessions/:id` | Delete a consumption session   | Authenticated |

### Reference Data

| Method | Endpoint   | Description                              | Access |
| ------ | ---------- | ---------------------------------------- | ------ |
| GET    | `/metrics` | Retrieve standardized metric definitions | Public |
| GET    | `/effects` | Retrieve standardized effect definitions | Public |

All endpoint paths listed above are relative to `/api/v1`.

Authenticated product and consumption session operations are
restricted to the user's organization.

### Access Levels

| Access Level  | Description                                                   |
| ------------- | ------------------------------------------------------------- |
| Public        | Authentication is not required                                |
| Authenticated | A valid authentication session is required                    |
| Authorized    | Authentication and resource-specific permissions are required |
| Admin         | The ADMIN role is required                                    |

---

## Authentication and Security

ReliefRoot implements server-side, session-based authentication
with PostgreSQL-backed session persistence.

Security is designed around authenticated identity, role-based
authorization, organization-level data isolation, and request validation.

### Authentication Architecture

- Argon2 password hashing
- Express Session for authentication session management
- PostgreSQL-backed session storage using connect-pg-simple
- Cookie-based session identification
- Authentication middleware for protected endpoints
- Session termination through logout
- Environment-based configuration of session secrets

### Authentication Flow

```text
Client
  |
  v
Login Request
  |
  v
Credential Validation
  |
  v
Argon2 Password Verification
  |
  v
Authentication Session Created
  |
  ├── PostgreSQL Session Storage
  |
  └── Session Cookie Returned to Client
```

Subsequent authenticated requests use the session cookie to identify
the corresponding server-side authentication session.

### Role-Based Access Control

ReliefRoot defines three user roles within the database schema.

| Role   | Description                           |
| ------ | ------------------------------------- |
| OWNER  | Organization ownership role           |
| ADMIN  | Administrative role                   |
| MEMBER | Standard organization membership role |

Role-based authorization is currently implemented for global
cultivar write operations.

Additional role-specific permissions will be expanded as
organization management functionality develops.

### Organization-Level Data Isolation

ReliefRoot uses an organization-centered data access model.

- Users are associated with an organization.
- Products belong to an organization.
- Consumption sessions belong to an organization.
- Protected resource operations enforce organization boundaries.
- Global reference data remains shared across organizations.

Organization isolation is enforced through application-level
authorization and database query constraints.

### Input Validation

Incoming requests are validated before database operations
are performed.

Implemented validation includes:

- Required field validation
- Request payload structure validation
- Username normalization
- Duplicate identity detection
- Consumption session payload validation
- Authentication and authorization checks

### Infrastructure Security

- PostgreSQL development port restricted to localhost
- PostgreSQL credentials externalized through environment variables
- Docker Compose fails when required database variables are missing or empty
- Local environment files excluded from source control
- Authentication session secrets managed independently of database credentials
- Example environment configuration provided through `.env.example`

### Ongoing Security Improvements

Security remains an active development responsibility.

Planned improvements include:

- Managed authentication session table migrations
- Consistent malformed request handling
- CI dependency lifecycle script security review
- Removal of unnecessary HTTP framework identification headers

Security-related development tasks are tracked in [TODO.md](TODO.md).

---

## Python Database CLI

ReliefRoot includes a standalone Python-based command-line interface
designed to simplify database inspection, development, and troubleshooting
without requiring a graphical database management application.

The CLI connects directly to the PostgreSQL development database
and operates independently of the Express API.

### Implemented Features

| Feature                      | Description                                                   |
| ---------------------------- | ------------------------------------------------------------- |
| Table Discovery              | Retrieve application tables while excluding internal tables   |
| Numbered Table Selection     | Select tables using numbered menu entries                     |
| Record Inspection            | View records from a selected table                            |
| Record Searching             | Search database records using user-provided criteria          |
| Database Statistics          | Retrieve record counts across database tables                 |
| Interactive Menu             | Navigate available database operations                        |
| Input Validation             | Reject invalid, empty, and out-of-range selections            |
| Sensitive Data Protection    | Redact authentication session data                            |
| Environment Configuration    | Configure database connectivity through environment variables |
| Cross-Platform Launcher      | Execute the CLI using the repository virtual environment      |
| Automated Regression Testing | Validate CLI behavior using Python unittest                   |

### CLI Architecture

```text
Developer / IDE
       |
       v
npm CLI Command
       |
       v
Node.js Launcher
       |
       v
Python Virtual Environment
       |
       v
Interactive CLI Menu
       |
       v
Database Operation
       |
       v
Psycopg
       |
       v
PostgreSQL
```

### Technology

The CLI is developed using:

- Python
- Psycopg 3
- python-dotenv
- PostgreSQL
- Python virtual environments
- Node.js for cross-platform CLI execution
- Python unittest for automated regression testing

### Database Access and Safety

The CLI is currently intended for local development and
read-only database inspection.

Database access considerations include:

- Environment-based database connection configuration
- Parameterized SQL queries for user-provided values
- Safe SQL identifier composition
- Table existence validation
- Limited record retrieval
- Exclusion of internal tables from interactive table discovery
- Authentication session data redaction
- Validation of numbered table selections

The CLI connects directly to PostgreSQL and does not use
the Express API's authentication or organization-level
authorization middleware.

Access should therefore remain restricted to trusted
development environments.

### CLI Directory Structure

```text
ReliefRoot/
├── .venv/                       # Local virtual environment (ignored)
├── tools/
│   └── db-cli/
│       ├── .env                 # Local database configuration (ignored)
│       ├── launcher.mjs
│       ├── main.py
│       ├── requirements.txt
│       └── tests/
│           ├── __init__.py
│           ├── test_database_errors.py
│           ├── test_display_records.py
│           └── test_input_validation.py
└── package.json
```

### Development Roadmap

Future CLI improvements may include:

- Advanced search and filtering
- Improved record output formatting
- Pagination and configurable record limits
- Database health diagnostics
- Organization-aware data inspection
- Expanded automated test coverage
- Developer workflow automation

The CLI also serves as an independent environment for exploring
Python development, SQL composition, database connectivity,
and automated testing within the ReliefRoot ecosystem.

---

## Local Development Setup

### Prerequisites

Ensure the following tools are installed before setting up ReliefRoot.

| Requirement | Version                                   |
| ----------- | ----------------------------------------- |
| Node.js     | 22.x                                      |
| npm         | Compatible with Node.js 22                |
| Git         | Current stable version                    |
| Docker      | Docker Compose support required           |
| Python      | 3.14 (required only for the database CLI) |

PostgreSQL is provided through Docker and does not require a
separate local installation.

### 1. Clone the Repository

```bash
git clone https://github.com/Ajthompson88/ReliefRoot.git
cd ReliefRoot
```

### 2. Install Dependencies

From the repository root, run:

```bash
npm ci
```

This installs the project dependencies using the committed
dependency lockfile.

### 3. Configure Environment Variables

Create a local environment configuration from the provided
example file.

```bash
cp .env.example .env
```

Generate a secure random value for the PostgreSQL password:

```bash
node -e "console.log(require('node:crypto').randomBytes(32).toString('hex'))"
```

Run the command again to generate an independent authentication
session secret.

Configure the required environment variables:

```dotenv
POSTGRES_USER=postgres
POSTGRES_PASSWORD=YOUR_DATABASE_PASSWORD
POSTGRES_DB=reliefroot

DATABASE_URL="postgresql://postgres:YOUR_DATABASE_PASSWORD@127.0.0.1:5433/reliefroot"

SESSION_SECRET=YOUR_GENERATED_VALUE
```

Replace the placeholder values with the generated credentials.

The PostgreSQL password must match the password specified in
`DATABASE_URL`. The authentication session secret must be generated
independently.

Docker Compose loads the root `.env` file through the provided
npm scripts. Required PostgreSQL variables must be present and
non-empty before Docker Compose can start the development database.

Never commit actual environment secrets or production credentials
to source control.

#### Existing Database Installations

PostgreSQL initialization variables are applied when a new database
volume is initialized. Changing `POSTGRES_PASSWORD` in the `.env`
file does not automatically rotate the password of an existing
database.

For an existing installation, connect to PostgreSQL:

```bash
docker exec -it reliefroot-postgres psql -U postgres -d reliefroot
```

Rotate the database password using the interactive PostgreSQL
password command:

```sql
\password postgres
```

Exit PostgreSQL:

```sql
\q
```

Update the password in the following locations:

- Root `.env`: `POSTGRES_PASSWORD`
- Root `.env`: `DATABASE_URL`
- `tools/db-cli/.env`: `POSTGRES_PASSWORD`

Verify application connectivity before recreating the database
container.

If Prisma reports an authentication failure, check whether an
existing shell-level `DATABASE_URL` is overriding the updated
environment file.

Back up important database contents before performing credential
rotation or infrastructure maintenance.

Do not remove the persistent PostgreSQL volume when rotating
credentials. Running Docker Compose with `down -v` removes the
database volume and its stored data.

### 4. Start the Database

Start the PostgreSQL development container:

```bash
npm run docker:up
```

Verify the container is running:

```bash
npm run docker:ps
```

The development database is configured with the following settings:

| Setting         | Value               |
| --------------- | ------------------- |
| Database Engine | PostgreSQL 16       |
| Container       | reliefroot-postgres |
| Host            | 127.0.0.1           |
| Host Port       | 5433                |
| Container Port  | 5432                |
| Database        | reliefroot          |

### 5. Initialize Prisma

Generate the Prisma Client:

```bash
npm run prisma:generate
```

Validate the Prisma schema:

```bash
npm run prisma:validate
```

Apply database migrations:

```bash
npm run prisma:migrate
```

Populate the default reference data:

```bash
npm run prisma:seed
```

### 6. Start the Backend API

From the repository root:

```bash
cd apps/api
npm run dev
```

The API runs in development watch mode, allowing source code
changes to be reflected automatically.

API endpoints are available under the `/api/v1` base path.

### 7. Inspect the Database

Prisma Studio provides a graphical interface for inspecting
database records.

From the repository root:

```bash
npm run prisma:studio
```

Alternatively, developers can use the standalone Python
database CLI.

### Python CLI Setup

The Python database CLI requires Python 3.14 and Node.js.

All setup commands should be executed from the ReliefRoot
repository root.

Create a Python virtual environment:

```bash
python -m venv .venv
```

Install the pinned Python dependencies using the virtual
environment interpreter.

Windows (Git Bash or PowerShell):

```bash
.venv/Scripts/python.exe -m pip install -r tools/db-cli/requirements.txt
```

Linux and macOS:

```bash
.venv/bin/python -m pip install -r tools/db-cli/requirements.txt
```

Create a `.env` file within `tools/db-cli/` containing
the local development database configuration:

```dotenv
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5433
POSTGRES_DB=reliefroot
POSTGRES_USER=postgres
POSTGRES_PASSWORD=YOUR_DATABASE_PASSWORD
```

The database name, username, and password must match the
PostgreSQL configuration defined in the root `.env` file.

When database credentials are rotated, update both environment
files to maintain consistent database connectivity.

The virtual environment and local environment configuration
files are excluded from version control.

Start the PostgreSQL development container:

```bash
npm run docker:up
```

Launch the CLI:

```bash
npm run cli
```

The Node.js launcher automatically selects the appropriate
Python interpreter from the repository virtual environment.

Manual virtual environment activation is not required when
using the npm CLI commands.

| Command            | Purpose                             |
| ------------------ | ----------------------------------- |
| `npm run cli`      | Launch the interactive database CLI |
| `npm run cli:test` | Execute Python CLI regression tests |

### Infrastructure Management

The repository provides several convenience scripts for
managing the development database.

| Command                  | Purpose                         |
| ------------------------ | ------------------------------- |
| `npm run docker:up`      | Start database infrastructure   |
| `npm run docker:down`    | Stop database infrastructure    |
| `npm run docker:restart` | Restart database infrastructure |
| `npm run docker:logs`    | Inspect container logs          |
| `npm run docker:ps`      | Display container status        |

### Prisma Management

| Command                   | Purpose                                    |
| ------------------------- | ------------------------------------------ |
| `npm run prisma:generate` | Generate Prisma Client                     |
| `npm run prisma:validate` | Validate the Prisma schema                 |
| `npm run prisma:migrate`  | Execute the development migration workflow |
| `npm run prisma:status`   | Inspect migration status                   |
| `npm run prisma:seed`     | Populate reference data                    |
| `npm run prisma:studio`   | Launch Prisma Studio                       |
| `npm run prisma:format`   | Format the Prisma schema                   |

---

## Testing and Continuous Integration

ReliefRoot incorporates automated testing, static analysis,
schema validation, and continuous integration to improve
application reliability and maintainability.

### Backend Testing

The backend uses the native Node.js Test Runner with tsx
to execute TypeScript-based regression tests.

Automated test coverage currently focuses on:

- User authentication
- Authentication session management
- Role-based authorization
- Cultivar access permissions
- Organization-level data isolation
- Request payload validation
- Consumption session validation
- Invalid request handling

Backend regression tests exercise the Express application
while using mocked database dependencies to isolate
application behavior.

### Python CLI Testing

### Python CLI Testing

The Python database CLI uses the standard library unittest
framework to execute automated regression tests.

Tests are maintained within `tools/db-cli/tests/` and use
mocked database dependencies where appropriate.

Current automated coverage includes:

- Database connection failure handling
- Record display behavior
- Decimal value formatting
- Authentication session data redaction
- Empty input rejection
- Numbered table selection validation
- Negative and zero selection rejection
- Out-of-range selection rejection
- Nonnumeric, decimal, and unsupported Unicode input rejection
- Search input validation

Execute the Python regression test suite from the repository
root:

```bash
npm run cli:test
```

The npm launcher executes the tests using the repository
virtual environment without requiring manual activation.

The current regression suite contains 14 automated tests.

Python CLI tests are also configured to execute independently
of the backend regression tests through GitHub Actions.

### Local Validation

The following commands should be executed from the repository
root before submitting significant application changes.

| Command                   | Purpose                              |
| ------------------------- | ------------------------------------ |
| `npm run prisma:generate` | Generate the Prisma Client           |
| `npm run prisma:validate` | Validate the database schema         |
| `npm run lint`            | Identify code quality issues         |
| `npm run format:check`    | Verify formatting consistency        |
| `npm run build`           | Compile the TypeScript backend       |
| `npm test`                | Execute backend regression tests     |
| `npm run typecheck:tests` | Validate TypeScript test compilation |
| `npm run cli:test`        | Execute Python CLI regression tests  |

Recommended validation sequence:

```bash
npm run prisma:generate
npm run prisma:validate
npm run lint
npm run format:check
npm run build
npm test
```

### Continuous Integration

GitHub Actions provides automated validation of repository
changes through a Node.js 22 development environment.

The continuous integration pipeline includes:

```text
                  Repository Change
                          |
                          v
                    GitHub Actions
                          |
             +------------+------------+
             |                         |
             v                         v
        Backend Job               Python CLI Job
             |                         |
        Setup Node.js              Setup Python
             |                         |
      Install Dependencies         Setup Node.js
             |                         |
      Generate Prisma Client       Create Virtual Environment
             |                         |
      Validate Prisma Schema       Install Python Dependencies
             |                         |
      Lint and Format Checks       Execute CLI Regression Tests
             |
      TypeScript Compilation
             |
      Backend Regression Tests
             |                         |
             +------------+------------+
                          |
                          v
                       CI Result
```

This pipeline helps identify regressions, compilation errors,
schema inconsistencies, and code quality issues before
changes are integrated.

### Git Hooks

Husky and lint-staged provide local pre-commit validation
of staged source files.

These tools help maintain consistent formatting and code
quality throughout the development process.

Local Git hooks complement continuous integration but
do not replace automated CI validation.

### Testing Roadmap

Future testing improvements may include:

- Expanded backend regression coverage
- Database-backed integration testing
- Authentication session persistence testing
- Database constraint and relationship testing
- Expanded Python CLI test coverage
- End-to-end application testing
- Automated test coverage reporting

Testing is treated as an ongoing development responsibility
rather than a one-time implementation task.

---

## Project Documentation

ReliefRoot maintains dedicated documentation to support
development, architectural decisions, database design,
project planning, and long-term maintainability.

### Documentation Resources

| Resource                                 | Purpose                                            |
| ---------------------------------------- | -------------------------------------------------- |
| [Project Documentation](docs/)           | Central project documentation directory            |
| [Database Documentation](docs/database/) | Database design and relational architecture        |
| [Database Infrastructure](database/)     | Prisma schema, migrations, and seed resources      |
| [Screenshots](docs/screenshots/)         | Visual documentation and implementation references |
| [Development Task Tracker](TODO.md)      | Active, planned, and completed development tasks   |
| [API Source](apps/api/)                  | Backend application implementation                 |
| [Database CLI](tools/db-cli/)            | Python-based database developer tooling            |

### Documentation Standards

Project documentation is maintained alongside application
development and is intended to reflect the current state
of the implementation.

Documentation priorities include:

- Architectural decision records (ADRs)
- Entity relationship diagrams (ERDs)
- Database schema documentation
- API behavior and endpoint documentation
- Development environment configuration
- Sprint planning and progress tracking
- Developer onboarding
- Testing and validation procedures

### Documentation Maintenance

Documentation should be reviewed when changes affect:

- Application architecture
- Database schemas and relationships
- API contracts
- Authentication and authorization
- Development workflows
- Infrastructure configuration
- Project dependencies

Documentation is treated as part of the development
lifecycle rather than a separate activity.
