# dbt Snowflake Demo

This project contains a minimal dbt setup for Snowflake.

## Setup

1. Install dbt and the Snowflake adapter.
2. Set Snowflake environment variables before running dbt.
3. Run `dbt debug` to validate the connection.

## Notes

- Keep credentials in environment variables rather than committing secrets.
- The project uses the local profile file in this directory.
