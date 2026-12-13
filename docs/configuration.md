# Configuration

The core owns cross-cutting application settings. Provider credentials, database connection details, S3 buckets and user-specific configuration belongs to the executable component that consumes then.

Precedence: built-in defaults, optional JSON file, then `PHI_*` environment variables. Never commit rendered `config.json` files or secrets.