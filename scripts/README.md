# Utility scripts

Keep repository-wide helpers small, documented, and safe by default.

- `setup/` - local environment checks and non-destructive setup helpers.
- `cleanup/` - explicit teardown helpers with clear scope and confirmation where appropriate.

Scripts should validate inputs, explain what they will change, fail clearly, and never delete broad paths or silently suppress errors.
