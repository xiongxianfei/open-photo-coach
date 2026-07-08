# Security Policy

OpenPhotoCoach does not collect, store, or process user photos in the first release.
The first repository slice is documentation-only and should not include API keys, image-generation secrets, upload services, backends, or personalized critique workflows.

## Reporting a Vulnerability

Please do not report security vulnerabilities in public issues if the report contains sensitive details.

Send the report through the repository's private security reporting channel if enabled, or contact a maintainer privately.
Include:

- affected file or commit;
- reproduction steps;
- potential impact;
- suggested mitigation, if known.

## Secrets

Do not commit API keys or generated-image service credentials.
Future automation that requires secrets must use explicitly approved GitHub Actions secrets.
