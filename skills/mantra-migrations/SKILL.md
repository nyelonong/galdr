---
name: mantra-migrations
description: Use before you design a database table or write, edit or review an SQL migration.
---

# Migrations

## Before you write

- Read the migration folder, the order of its files and how its runner applies them.
- Make sure that no other migration uses the version that you pick.
- Find each writer and each reader of the table: queries, validation and other services.

## History

- Edit a migration only while it is local.
- After dev, staging or production ran a migration, add a new migration. Do not edit the old one.
- If you do not know where a migration ran, ask the user.

## Design

- Add a table only for an approved feature.
- Put a database constraint only on identity, ownership, foreign keys, uniqueness and invariants. Keep states and formats in the application code.
- Use soft delete for business data. Add no cascade delete that no requirement asks for.
- Add an index or a constraint only for a real query, a uniqueness need or a measurement.
- Do not add an index that is the same as an index that exists.
- Do not keep a column or an index that nothing reads.

## Proof

- Run the parser, linter or runner of the repository.
- Test on an isolated real database, not a shared one.
- Read the schema after the migration and check its constraints and indexes.
- Test the rollback only if the repository uses rollbacks.
- Never change a test to make a migration pass.

The migration is complete when each proof step above passed after your last change.
