# Policies

A policy is a file, `andesops.toml`, where a team writes what AndesOps cannot know: what is
critical, what must never happen in a pipeline and which exceptions are accepted.

```bash
andesops scan --plan plan.json --policy andesops.toml --format text --include-addresses
```

The recipes below are complete files. Copy the one that is closest to what you need.

## Mark what is critical, without blocking

The best first policy. Changes of what you mark go up a level, and changes of what it depends on
say so. New resources and tags stay as they are.

```toml
version = 1

[[critical]]
name = "Production"
addresses = ["module.production.*"]

[[critical]]
name = "Customer database"
addresses = ["azurerm_postgresql_flexible_server.customers"]
```

## Block everything high

```toml
version = 1
fail_on = "high"
```

Do this when the team has seen some reviews and knows what is usually high.

## Never delete a database from a pipeline

It blocks the change whatever its level, and no exception can open it:

```toml
version = 1

[[deny]]
name = "Databases are never deleted by a pipeline"
operations = ["delete", "replace"]
types = ["azurerm_mssql_*", "azurerm_postgresql_*", "azurerm_mysql_*", "azurerm_cosmosdb_*"]
```

## Protect the network of production

```toml
version = 1

[[deny]]
name = "The production network is changed by the network team"
operations = ["update", "delete", "replace"]
types = ["azurerm_virtual_network*", "azurerm_subnet*", "azurerm_network_security_*", "azurerm_route*"]
addresses = ["module.production.*"]
```

## Accept a planned change

`fail_on` would block this replacement. The exception lets it pass until a date, and only that
operation on those resources:

```toml
version = 1
fail_on = "high"

[[accept]]
name = "Planned rename of the lab network"
operations = ["replace"]
addresses = ["azurerm_virtual_network.lab", "azurerm_subnet.lab[*]"]
reason = "The lab is empty and is recreated on purpose."
expires = 2027-06-30
```

It stops working after that day, so nobody has to remember to remove it.

## Write patterns

- `*` matches any text, including dots and brackets. Everything else is literal.
- All the conditions of a rule must match: `types` **and** `addresses` **and** `operations`.
- Quote with `'` when the address contains `"`, such as `'azurerm_subnet.lab["app"]'`.
- If a critical rule matches nothing, the review says so. It can be a typing mistake, or a plan of
  another environment.

## Protect the policy

Whoever can edit the policy can weaken it. If your pipeline reads it from the pull request, its
author could change it in the same request. Ask for a review of that file, or read it from the
main branch. See [how](https://github.com/AndesOps/andesops/blob/main/docs/policy.md#protect-the-policy).

Every key is described in the
[policy reference](https://github.com/AndesOps/andesops/blob/main/docs/policy.md).
