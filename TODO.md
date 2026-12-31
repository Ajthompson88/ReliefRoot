# ReliefRoot Development Tracker

Actionable findings from the repository health check. Each work-item heading is the canonical source
of its permanent RR identifier and bracketed state. Heading states must agree with their sections;
do not infer state from prose or use separate Status fields. Implementation has not started for the
planned items below.

Preserve item IDs when moving items. Mark an item Completed only after its acceptance criteria are
satisfied and relevant validation passes. Retain completed items for reference.

## In Progress

None.

## Planned

### TODO RR-006 [PLANNED]: Complete and refresh development documentation

Priority: Low

The development setup guide is empty. README and sprint documentation describe implemented features as
pending and list removed organization endpoints.

Acceptance criteria:

- [ ] Document prerequisites, environment setup, database setup, and API startup commands.
- [ ] Document validation and available test commands accurately.
- [ ] Reconcile current feature status and endpoint listings with implemented routes.
- [ ] Preserve historical sprint notes while clearly distinguishing the current state.
- [ ] Verify documented commands and paths against the repository and check changed Markdown formatting.

### TODO RR-010 [PLANNED]: Bring session-table ownership under managed database migrations

Priority: Medium

Ensure the PostgreSQL session table used by `connect-pg-simple` is created and managed through the
repository's migration strategy rather than runtime `createTableIfMissing`.

Acceptance criteria:

- [ ] Session-table creation is no longer performed automatically at application runtime.
- [ ] Required session-table schema is represented by an appropriate managed migration.
- [ ] Existing authentication/session behavior remains functional.
- [ ] Existing session data is not reset or deleted.
- [ ] No already-applied migration is modified.
- [ ] Relevant authentication/session regression tests pass.
- [ ] Standard validation passes.

### TODO RR-011 [PLANNED]: Review CI dependency-install security

Priority: Medium

SonarCloud reports that the CI dependency installation permits package
lifecycle scripts to execute during `npm ci`. Determine whether lifecycle
scripts are required by the current build before changing installation
behavior.

Acceptance criteria:

- [ ] Identify repository dependencies or project scripts that require lifecycle scripts during CI installation.
- [ ] Determine whether `npm ci --ignore-scripts` is compatible with the current Prisma generation and build workflow.
- [ ] Prevent unnecessary package lifecycle-script execution during CI when it can be done safely.
- [ ] Preserve successful dependency installation, Prisma generation, linting, formatting checks, and build.
- [ ] Verify the resulting CI workflow passes.
- [ ] Resolve or appropriately disposition the corresponding SonarCloud security finding.

### TODO RR-012 [PLANNED]: Reduce unnecessary Express information disclosure

Priority: Low

SonarCloud reports that the Express application exposes framework version
information through its default response headers.

Acceptance criteria:

- [ ] Disable unnecessary Express framework-identification headers.
- [ ] Verify normal API responses remain unchanged apart from the removed identification header.
- [ ] Add or update relevant regression coverage if appropriate.
- [ ] Verify standard project validation passes.
- [ ] Resolve the corresponding SonarCloud security finding.

### TODO RR-015 [IN PROGRESS]: Externalize PostgreSQL development credentials

Priority: High

Docker Compose contains hardcoded PostgreSQL development credentials,
creating a security concern identified by SonarCloud. Externalize
database credentials while preserving existing development data
and application connectivity.

Acceptance criteria:

- [x] Remove hardcoded PostgreSQL credentials from Docker Compose.
- [x] Require non-empty PostgreSQL environment variables.
- [x] Update the root environment configuration template.
- [x] Explicitly load the root environment file through Docker npm scripts.
- [x] Verify actual environment files are excluded from version control.
- [x] Rotate the existing PostgreSQL database password.
- [x] Verify Prisma and Python CLI database connectivity.
- [x] Recreate the PostgreSQL container without removing its persistent volume.
- [x] Verify existing database records and migration history remain intact.
- [x] Verify standard project validation and regression tests pass.
- [x] Document environment configuration and credential rotation procedures.
- [ ] Verify GitHub Actions and SonarCloud checks pass.

Implementation notes:

- Docker Compose requires POSTGRES_USER, POSTGRES_PASSWORD,
  and POSTGRES_DB through environment variable interpolation.
- All Docker npm scripts explicitly load the root .env file.
- PostgreSQL remains restricted to localhost on port 5433.
- Rotated the existing PostgreSQL password using the interactive
  PostgreSQL password command.
- Resolved a stale shell-level DATABASE_URL that prevented Prisma
  authentication after credential rotation.
- Resolved mismatched credentials between the root and Python CLI
  environment files.
- Recreated the PostgreSQL container while preserving the existing
  docker_reliefroot_postgres_data volume.
- Prisma migration status, database connectivity, lint, formatting,
  build, test type checking, and regression tests pass.
- README documents secure credential generation, existing database
  password rotation, environment synchronization, and volume preservation.
- No database schema changes, new dependencies, or migrations required.

## Blocked

None.

## Completed

### TODO RR-014 [COMPLETED]: Harden Python database CLI execution and usability

**Priority:** Medium

**Objective**

Improve the reliability, usability, security, and maintainability
of the Python database CLI while preserving its role as a local
database inspection tool.

**Acceptance Criteria**

- [x] Exclude Prisma migration and authentication session tables from interactive table discovery.
- [x] Provide numbered table selection.
- [x] Validate empty, invalid, negative, decimal, Unicode, and out-of-range table selections.
- [x] Preserve authentication session data redaction.
- [x] Remove generated Python bytecode from version control.
- [x] Exclude Python virtual environments and generated bytecode from Git.
- [x] Verify local database configuration remains excluded from Git.
- [x] Pin direct Python dependency versions.
- [x] Implement a cross-platform Python interpreter launcher.
- [x] Support CLI execution without manual virtual environment activation.
- [x] Support regression testing through the npm launcher.
- [x] Configure an independent Python CLI continuous integration job.
- [x] Update CLI setup, architecture, testing, and CI documentation.
- [ ] Verify GitHub Actions execution.
- [ ] Verify SonarQube quality gate.

**Implementation Notes**

- Excluded `_prisma_migrations` and lowercase `session` from
  interactive table discovery while preserving the application
  `Session` table.
- Implemented numbered table selection with explicit integer
  conversion and range validation.
- Removed previously tracked Python bytecode files.
- Standardized the Python virtual environment at the repository root.
- Pinned psycopg and python-dotenv dependency versions.
- Introduced a dependency-free Node.js launcher that resolves
  the platform-specific Python interpreter.
- Preserved interactive terminal input, output, and process
  exit status.
- Added a dedicated Python CLI job to GitHub Actions.
- Preserved the existing backend CI validation workflow.

**Validation**

- [x] Python dependency imports.
- [x] Interactive CLI execution on Windows.
- [x] Infrastructure table exclusions.
- [x] CLI execution without manual virtual environment activation.
- [x] Python regression tests: 14/14 passed.
- [x] Backend regression tests: 36/36 passed.
- [x] Prisma schema validation.
- [x] ESLint.
- [x] Prettier formatting.
- [x] TypeScript production compilation.
- [x] TypeScript test compilation.
- [ ] GitHub Actions Python CLI job.
- [ ] SonarQube quality gate.

### TODO RR-009 [COMPLETED]: Handle product deletion conflicts without deleting sessions

Priority: Medium

Implemented targeted Prisma P2003 exception handling in the product deletion
service. Foreign-key constraint violations now return HTTP 409 Conflict
through the existing ApiError and global error-handling infrastructure.

Acceptance criteria:

- [x] Return HTTP 409 with a clear message when sessions prevent product deletion.
- [x] Preserve the referenced product and its sessions when deletion is rejected.
- [x] Preserve organization isolation, missing-product behavior, and deletion of unreferenced products.
- [x] Add regression coverage for deletion conflicts and verify relevant database behavior when available.
- [x] Verify the tests and standard project validation pass without weakening foreign-key constraints.

Implementation notes:

- Reproduced the original HTTP 500 response against the live PostgreSQL database.
- Confirmed Prisma P2003 originated from the Session_productId_fkey constraint.
- Added targeted exception translation within the product service.
- Preserved unexpected exception propagation to the global error handler.
- Verified product and session preservation directly through PostgreSQL queries.
- Added product.integration.test.ts with six regression scenarios.
- Preserved existing database schema and restrictive foreign-key constraints.
- Extracted shared HTTP server initialization and cleanup into
  apps/api/tests/helpers/testServer.ts.
- Migrated all six HTTP integration test files to the shared server helper.
- Extracted authenticated session cookie generation into
  apps/api/tests/helpers/testAuth.ts.
- Migrated three integration test files to the shared authentication helper.
- Replaced unsafe session cookie non-null assertions with explicit assertions.
- Added a dedicated TypeScript configuration for integration tests.
- Added the typecheck:tests npm script for static test validation.
- Corrected potentially undefined product references in two integration tests.
- Refactored duplicated test infrastructure identified by SonarQube without
  weakening quality gate thresholds or excluding test files.

Validation:

Validation:

- Prisma schema validation passed.
- ESLint passed.
- Prettier passed.
- TypeScript production build passed.
- Dedicated integration test TypeScript validation passed.
- Product integration tests: 7/7 passed.
- Cultivar integration tests: 7/7 passed.
- Write validation integration tests: 9/9 passed.
- Full regression suite: 36/36 passed.
- Structural verification confirmed:
    - One shared HTTP server initialization implementation.
    - One shared HTTP server cleanup implementation.
    - Six integration test files using the shared server helper.
    - One shared authentication helper implementation.
- SonarQube quality gate verification pending.

### TODO RR-008 [COMPLETED]: Preserve client responses for request-body parsing errors

Priority: Medium

The global error handler handles ApiError but converts other errors to HTTP 500, including request-body
parser errors. A synthetic parser error carrying HTTP 400 was confirmed to become HTTP 500 during the
health check.

Acceptance criteria:

- [x] Return HTTP 400 for malformed JSON and HTTP 413 for oversized request bodies.
- [x] Use the existing client-error response format without exposing internal error details.
- [x] Preserve existing ApiError handling and HTTP 500 responses for unexpected server errors.
- [x] Add regression coverage for parser errors and verify the tests and standard validation pass.

Implementation notes:

- Centralized request-body parser error handling in the global error middleware.
- Recognize `entity.parse.failed` and `entity.too.large` errors and return HTTP 400 and HTTP 413,
  respectively.
- Removed redundant route-specific `writeBodyErrors` middleware and its registrations.
- Preserved existing ApiError responses and generic HTTP 500 responses for unexpected errors.
- Added dedicated HTTP integration coverage in `apps/api/tests/error.integration.test.ts`.
- Tests cover valid JSON, malformed JSON, oversized payloads, custom ApiError responses,
  unexpected errors, and internal SyntaxError handling.
- Tests use an isolated Express application with a 1 KB request-body limit. The production
  request-body limit remains unchanged.
- Dedicated integration tests pass (7 reported tests), and the full regression suite passes
  (29 reported tests). ESLint, Prettier, and the production TypeScript build also pass.

### TODO RR-013 [COMPLETED]: Modernize and standardize CI execution

Priority: Medium

The CI workflow used Node-20-based action versions, followed the moving `ubuntu-latest` runner,
and duplicated the integration-test command instead of using the repository's canonical test script.

Acceptance criteria:

- [x] Upgrade `actions/checkout` and `actions/setup-node` to versions that use the current action runtime.
- [x] Pin the hosted runner to `ubuntu-24.04`.
- [x] Retain Node 22 as the tested application runtime.
- [x] Run the integration suite through the root `npm test` script used by developers.
- [x] Preserve Prisma generation and validation, linting, formatting checks, and the TypeScript build.

Implementation notes:

- CI now uses `actions/checkout@v5` and `actions/setup-node@v5` while explicitly retaining
  `node-version: 22` for ReliefRoot.
- The workflow is pinned to `ubuntu-24.04` so future changes to `ubuntu-latest` do not silently
  alter the build environment.
- The integration-test step now runs `npm test`, keeping local and CI verification aligned.

### TODO RR-001 [COMPLETED]: Protect cultivar write endpoints

Priority: High

The cultivar POST, PATCH, and DELETE routes previously lacked authentication and authorization, allowing anonymous
callers to modify global records shared across organizations.

Acceptance criteria:

- [x] Require authentication for every cultivar write endpoint.
- [x] Define and enforce who may modify global cultivars.
- [x] Verify anonymous and unauthorized writes are rejected without changing data.
- [x] Verify authorized writes still work and relevant validation passes.

Implementation notes:

- Writes reuse session authentication and load the current user before enforcing an ADMIN-only
  service policy. Cultivars are global; self-registered OWNER accounts and MEMBER accounts receive 403. Missing or deleted-user sessions receive 401. Public reads remain unchanged.
- Focused HTTP regression checks pass (7 tests), including authorized CRUD, rejected writes with no
  Prisma writes or data changes, spoofed roles, and role revocation. Run
  `node --import tsx --test apps/api/tests/cultivar.integration.test.ts`.
- Tests use real routes and in-memory sessions with mocked Prisma methods. Live database persistence,
  PostgreSQL sessions, and login/registration integration are not covered. RR-005 remains planned for
  broader regression infrastructure and the npm test entry point; it no longer starts from zero tests.
- Prisma validation, lint, formatting, build, and `git diff --check` pass. All seven focused
  regression checks pass. The pre-existing `AGENTS.md` formatting issue was resolved with
  whitespace-only changes; all RR-001 acceptance criteria are satisfied.
- Access policy and test limitations are documented in `docs/api/cultivars.md`.

### TODO RR-002 [COMPLETED]: Validate product, cultivar, and organization writes

Priority: Medium

Write endpoints pass unvalidated request data to services and Prisma. Invalid types can produce HTTP
500 responses, and product weights and percentages lack range checks.

Acceptance criteria:

- [x] Validate required fields, types, and allowed values for supported create and update operations.
- [x] Validate product numeric ranges and referenced cultivar IDs.
- [x] Return consistent client errors for invalid input before attempting writes.
- [x] Verify valid writes and partial updates remain supported and relevant validation passes.

Implementation notes:

- Create/update middleware validates JSON-object bodies, required names, enum values, nullable product
  fields, and finite numeric ranges. Percentages accept 0 through 100; package weight accepts zero
  through values below 1e35 to fit the existing Decimal(65,30) column. Null characters are rejected.
- Product services check supplied cultivar references before writes. PATCH preserves omitted fields,
  supports empty objects, and accepts explicit null for nullable fields. Existing authentication,
  ADMIN authorization, organization isolation, field allowlists, and public reads remain in place.
- Malformed JSON and primitive bodies return 400 through parser-error handling limited to these
  create/update paths. Broader parser handling remains outside this task. Organization creation is
  through registration, which retains its existing organizationName validation.
- Added focused HTTP regression coverage in apps/api/tests/writeValidation.integration.test.ts.
  Both this suite and the unchanged RR-001 suite pass (16 reported tests total). Test type-checking,
  Prisma validation, lint, formatting, build, and git diff --check pass.
- Tests use in-memory Prisma doubles and do not verify live PostgreSQL persistence or concurrent
  cultivar deletion. Validation rules and the test command are documented in docs/api/write-validation.md.

### TODO RR-003 [COMPLETED]: Normalize registration usernames before duplicate checks

Priority: Medium

Registration checks the original username for duplicates but stores its trimmed value. A padded
duplicate can bypass the check and produce HTTP 500 instead of a conflict response.

Acceptance criteria:

- [x] Use the same normalized username for duplicate checking and persistence.
- [x] Return HTTP 409 for a duplicate username, including surrounding-whitespace variants.
- [x] Preserve optional username behavior and verify relevant validation passes.

Implementation notes:

- Registration normalizes an optional username once before duplicate lookup and persistence, ensuring
  both operations use the same trimmed value.

- Added HTTP regression coverage for trimmed username persistence, surrounding-whitespace duplicate
  detection returning 409, and registration without a username.

- Authentication regression tests use real routes, validation middleware, controllers, and services
  with in-memory Prisma doubles and do not modify development data.

- Prisma validation, lint, build, git diff --check, and the full integration suite pass (20 tests).

### TODO RR-004 [COMPLETED]: Restrict development PostgreSQL network exposure

Priority: Medium

Docker Compose publishes PostgreSQL on all host interfaces using the default development password.
Restrict the development port to localhost to remove unintended network exposure.

Acceptance criteria:

- [x] Bind the published PostgreSQL port to localhost.
- [x] Verify local database access still works and the port is not published on all interfaces.
- [x] Document the local-only development configuration and verify relevant configuration checks pass.

Implementation requires approval for Docker infrastructure changes under AGENTS.md.

Implementation notes:

- Docker Compose publishes PostgreSQL as `127.0.0.1:5433:5432`, restricting the development database port to the local host.
- `docker compose config` confirms `host_ip: 127.0.0.1`, and the running container reports `127.0.0.1:5433->5432/tcp`.
- Prisma validation passes and migrations are up to date, confirming local database access remains functional.

### TODO RR-005 [COMPLETED]: Add executable automated regression tests

Priority: Medium

The repository now exposes its existing integration regression suite through the root npm test script.
Coverage includes authentication behavior, organization isolation, cultivar access control, write validation,
and username normalization without writing to existing development data.

Acceptance criteria:

- [x] Provide an npm test script that runs executable tests and exits unsuccessfully on failures.
- [x] Cover authentication, organization isolation, and rejection of unauthorized cultivar writes.
- [x] Cover invalid write payloads and username normalization behavior.
- [x] Keep tests repeatable and isolated from existing development data.
- [x] Verify the tests and standard project validation pass.

Prefer existing dependencies; obtain approval before adding a test dependency.

### TODO RR-007 [COMPLETED]: Correct session payload validation

Priority: Medium

Session creation requires a request-body organizationId even though the controller derives ownership
from the authenticated user. Null metric and effect entries throw TypeError instead of returning a
client error, and an object-valued productId passes update validation. These cases were reproduced
without database writes during the health check.

Acceptance criteria:

- [x] Remove the requirement for a request-body organizationId and preserve authenticated ownership.
- [x] Validate supported session field types, including productId, before service or Prisma calls.
- [x] Reject null or invalid metric/effect entries with consistent HTTP 400 responses.
- [x] Verify valid session creation and partial updates remain supported without a body organizationId.
- [x] Add relevant regression coverage and verify the tests and standard project validation pass.
