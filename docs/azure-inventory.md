# Who uses it in Azure

Your plan shows only what your Terraform manages. If another team keeps its diagnostics in the storage
account that you are going to delete, the plan does not say it. With an inventory of Azure, the review
does.

## Use it

You need the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) and the role Reader.
The commands are the same in Linux, macOS and Windows:

```bash
az login
andesops inventory --save azure.json
andesops scan --plan plan.json --inventory azure.json --format text --include-addresses
```

It works for every type of Azure resource that the plan deletes or replaces.

## Read the result

| Line | Meaning | Level |
| --- | --- | --- |
| **Used by** | They need what disappears | High |
| **Contains** | They disappear with it, and the plan does not show them | High |
| **Also connected to** | What it used, which stays | Only information |

## What Azure does not know

If an application signs in to a database with a user and a password, Azure does not record it, and
AndesOps cannot see it. It sees a connection when there is a reference between the resources, an
address of Azure in their settings, or a managed identity with a role.

The file has names of your infrastructure: do not publish it. The
[complete guide](https://github.com/AndesOps/andesops/blob/v0.1.0-alpha.10/docs/azure-inventory.md)
explains the permissions, the privacy and the other limits.
