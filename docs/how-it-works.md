# How it works

```mermaid
flowchart TD
    P[plan.json] --> C["1. What changes"]
    P --> D["2. What depends on it"]
    C --> R["3. Rules"]
    D --> R
    T[andesops.toml] --> R
    R --> V["4. Review"]
```

1. **What changes.** It reads each change of the plan: create, update, replace or delete.
2. **What depends on it.** It follows the references of your configuration through modules,
   `count` and `for_each`. For removed resources, it uses the previous state in the plan.
3. **Rules.** Each rule describes a condition, such as "a type that can hold data is deleted". If
   several apply, the highest level wins and all the reasons are shown.
4. **Review.** It orders the changes and says what to check.

## Is it artificial intelligence?

No. There is no model and no guess: these are published rules. The same plan and policy always
give the same review, and every reason has the number of its rule, so anyone can check it.

## What happens with your data

- Everything runs on your computer or your pipeline. AndesOps has no server.
- It reads the files that you give it. A review has no access to your cloud and needs no credentials.
- Only `andesops inventory --save` asks Azure, with your own session of the Azure CLI, and only reads.
- Reports never contain the values of your resources. They say that SSH opens to the internet,
  not from which address.
- The names of your resources appear only if you ask for them.

The GitHub action and the Azure Pipelines template also use the network, to download the engine
and to write the comment.

## What it cannot see

| It does not see | Example |
| --- | --- |
| What is not in the plan | A resource of another team. In Azure, an [inventory](azure-inventory.md) shows who uses what you delete |
| How a service is used | Whether anyone connects to that database today, or with which password |
| Whether a rule is correct | That port 8443 should have been 443 |
| Some references | Those inside `dynamic` blocks or `replace_triggered_by`, which Terraform does not include |
| The future | It does not predict outages |

When the evidence is missing and AndesOps can notice it, the level goes up.

## Which clouds

| Provider | What AndesOps knows |
| --- | --- |
| Any | Replacement, deletion, updates and what depends on each resource |
| Azure, `azurerm` | Also lost data, open ports, public access, encryption, copies, capacity and protections |
| Azure, `azapi` | The same rules, when the type has an equivalent in `azurerm` |
| Microsoft Entra ID, `azuread` (formerly Azure AD) | Also administrator roles, permissions of applications, conditional access and identities |

## OpenTofu

AndesOps gives the same review for OpenTofu and Terraform. Every change is tested with OpenTofu
1.12 and 1.13, without a cloud provider.

There is one difference. OpenTofu does not record whether a plan is complete, so you have to say
that it made the plan, and that `-target` or `-exclude` did not limit it:

```bash
tofu plan -out=tfplan
tofu show -json tfplan > plan.json
andesops scan --plan plan.json --opentofu --format text --include-addresses
```

## How is it different from other tools

| Tool | Question |
| --- | --- |
| `terraform plan` | What will change? |
| A static scanner | Is this configuration secure? |
| **AndesOps** | What does this change affect, and what should I check before approving it? |

They complement each other. A scanner reports a port that was always open; AndesOps reports the
change that opens it.
