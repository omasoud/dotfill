# Changelog

All notable changes to this project will be documented in this file. The format
is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

Release notes are grouped by version and category. Dates use the `YYYY-MM-DD`
format.

## [Unreleased]

## [1.5.2] - 2026-12-11

### Fixed

- Windows installations now require `pymsalruntime` 0.20.8 or newer, which
  provides Python 3.15 wheels and keeps silent Entra detection available.

### Security

- Require `certifi` 2026.10.18 or newer to address
  [GHSA-6q48-6c7w-9gw2](https://github.com/advisories/GHSA-6q48-6c7w-9gw2).

## [1.5.1] - 2026-09-29

### Changed

- The `entra` detector now obtains its Microsoft Graph token through MSAL's
  Windows broker support in process instead of an encoded Windows PowerShell
  helper, so it no longer starts `powershell.exe`. This removes a common
  endpoint-security trigger. `msal[broker]` is now a Windows-only dependency.
- Built-in client ID requests now use the `https://graph.microsoft.com/.default`
  scope; entra diagnostics are derived from broker status and include a new
  `client_id is missing the broker redirect URI` message.

### Fixed

- Timed-out Entra lookups no longer overlap subsequent retries, including
  after configuration changes. Expired lookups skip further token and Graph
  requests, and retries resume once the previous worker exits.

## [1.5.0] - 2026-09-29

### Added

- Added an opt-in `entra` identity detector that silently reads the signed-in
  user's email addresses from Microsoft Graph `/me` through the Windows sign-in
  broker, with optional `client_id` and `tenant` settings.
- Added the detector-neutral `email_by_domain` source and
  `entra.email_by_domain`, plus per-detector `priority`.
- Added background identity detection with session caching and retry backoff;
  the dashboard shows pending detection, identity diagnostics, and the
  detector that supplied each value, and refreshes itself when detection
  finishes or a retry is due.

### Changed

- Unresolved identities no longer fail state construction. Dependent derived
  variables are reported as `unresolved`, and service token-page and test URLs
  resolve independently so only the affected action is disabled.
- The Windows AD detector reads the signed-in user's SAM name and UPN without
  contacting a directory, so they survive directory lookup failures.

### Fixed

- Windows AD probe timeouts no longer embed the generated probe script in
  diagnostics.
- Identity polling deadlines now expire when detector configuration changes
  behind a stalled lookup, instead of keeping the dashboard polling forever.
- Retry backoff remains capped during long failure streaks without overflowing
  and repeatedly restarting detector probes.

## [1.4.1] - 2026-07-23

### Fixed

- Made packaged JavaScript responses use an explicit JavaScript media type so
  host-level `.js` mappings cannot leave the local dashboard blank.

## [1.4.0] - 2026-07-18

### Added

- Added explicit user-domain LDAP lookup for Windows AD facts, with validated
  domain hints and a controlled serverless compatibility fallback.
- Added optional wrapper name/version metadata to `run_dotfill(...)` and the
  dashboard version display.

### Fixed

- Made repeated derived-default requests idempotent and guarded dashboard row
  actions while a request is in flight.

## [1.3.2] - 2026-06-13

### Fixed

- Fixed import mapping table layout so long variable names and target dropdowns
  stay inside the import wizard background, with horizontal scrolling only when
  needed.

## [1.3.1] - 2026-06-09

### Fixed

- Fixed `--env-path <directory>` so it resolves to that directory's `.env`
  file instead of treating the directory itself as the target file.
- Fixed import wizard status recomputation so manually mapping a source value to
  an occupied target with the same value shows `No change` instead of
  `Replace`, while imported values remain masked.

## [1.3.0] - 2026-06-06

### Added

- Added dashboard actions and a guarded API path to fill missing derived
  variables or reset diverged derived variables to their computed defaults.
- Added import-commit fill-in behavior for missing derived variables when a
  computed default is available.
- Added user-facing guidance for creating a first `config.toml` from a
  sanitized existing `.env` file with help from an AI coding agent.
- Added README guidance and a public example-repo link for wrapper-package use
  cases.

### Changed

- Clarified identity and derived variable states in maintainer documentation.
- Improved dashboard state refresh handling so a successful refresh clears a
  previous load error.

## [1.2.0] - 2026-06-05

### Added

- Added a practical security policy with supported-version and private
  vulnerability reporting guidance.
- Added a PyPI project metadata link to the repository security policy.

### Changed

- Hardened local API error responses so service-test transport and URL-template
  failures do not expose raw exception details to the web UI.
- Removed the typed-path import endpoint and UI flow. Import now uses browser
  Browse or drag-and-drop file content instead of asking the localhost server to
  read arbitrary paths.

### Security

- Addressed CodeQL findings for DOM XSS, path injection, and stack-trace
  exposure in the local web UI and API.

## [1.1.0] - 2026-06-05

### Added

- Added a public service icon registry with documented service icon keys.
- Added bundled service icon symbols for server, database, terminal, shield,
  search, globe, and lock use cases.

### Changed

- Unknown configured service icon names now raise config schema errors instead
  of rendering as blank icons.
- Frontend icon rendering now falls back to the key icon if a bundled SVG
  symbol is unavailable.

## [1.0.0] - 2026-06-05

### Added

- Added local SVG favicon support for the web UI.
- Added expanded service-test authentication coverage and documentation.

### Changed

- Enhanced service authentication support with multiple auth types.
- Updated user and maintainer documentation for service-test authentication.

## [0.3.0] - 2026-06-03

### Added

- Added the import testing feature for validating import aliases and source
  variables.
- Added web UI theme toggle support.

## [0.2.0] - 2026-06-01

### Added

- Added display and comparison metadata for identity and derived variable
  configuration.
- Added design and implementation specs for locked profiles and identity
  metadata.

### Changed

- Documented `run_dotfill` parameters in more detail.

## [0.1.0] - 2026-06-01

### Added

- Added the initial local-only dotfill CLI, API, configuration, documentation,
  and web UI.
- Added MIT licensing and PyPI publishing project metadata.

[Unreleased]: https://github.com/omasoud/dotfill/compare/v1.5.2...HEAD
[1.5.2]: https://github.com/omasoud/dotfill/compare/v1.5.1...v1.5.2
[1.5.1]: https://github.com/omasoud/dotfill/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/omasoud/dotfill/compare/v1.4.1...v1.5.0
[1.4.1]: https://github.com/omasoud/dotfill/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/omasoud/dotfill/compare/v1.3.2...v1.4.0
[1.3.2]: https://github.com/omasoud/dotfill/compare/v1.3.1...v1.3.2
[1.3.1]: https://github.com/omasoud/dotfill/compare/v1.3.0...v1.3.1
[1.3.0]: https://github.com/omasoud/dotfill/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/omasoud/dotfill/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/omasoud/dotfill/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/omasoud/dotfill/compare/v0.3.0...v1.0.0
[0.3.0]: https://github.com/omasoud/dotfill/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/omasoud/dotfill/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/omasoud/dotfill/releases/tag/v0.1.0
