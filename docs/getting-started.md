# Getting started

In five minutes you will review a real change of an Azure network. You do not need Terraform or
an Azure account.

**You need:** Python 3.12 or later. Check it with `python3 --version`.

## 1. Install AndesOps

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install https://github.com/AndesOps/andesops/releases/download/v0.1.0-alpha.8/andesops-0.1.0a8-py3-none-any.whl
```

On Windows, activate it with `.venv\Scripts\activate`. AndesOps was tested on Linux and macOS.

## 2. Download an example plan

It comes from a real network, without any account data:

```bash
curl -fsSLo plan.json https://raw.githubusercontent.com/AndesOps/andesops/v0.1.0-alpha.8/tests/fixtures/azurerm/rename.plan.json
```

Someone changed one word: the name of a virtual network.

## 3. Review it

```bash
andesops scan --plan plan.json --format text --include-addresses
```

<!-- review: rename.plan.json --include-addresses -->
```text
AndesOps change review

  Overall attention: HIGH
  Changes: 2 high, 2 medium, 0 low

HIGH
  - azurerm_virtual_network.lab: replace (delete first)
    Will be replaced and 3 resources depend on it. [AO-RISK-001]
    Cause: name cannot be changed in place.
    Check: Review the resources that depend on it and plan for their interruption.
  - azurerm_subnet.lab["app"]: replace (delete first)
    Will be replaced and 1 resource depends on it. [AO-RISK-001]
    Cause: virtual_network_name cannot be changed in place.
    Check: Review the resources that depend on it and plan for their interruption.

MEDIUM
  - azurerm_subnet.lab["data"]: replace (delete first)
    Will be replaced; no dependents were observed. [AO-RISK-003]
    Cause: virtual_network_name cannot be changed in place.
    Check: Confirm that nothing outside this configuration uses it.
  - azurerm_subnet_network_security_group_association.app: replace (delete first)
    Will be replaced; no dependents were observed. [AO-RISK-003]
    Cause: subnet_id cannot be changed in place.
    Check: Confirm that nothing outside this configuration uses it.

Decision: ADVISORY (nothing selected to block)
```

One word replaces four resources. The network and the `app` subnet are high because something
else depends on them. [Reading a review](reading-a-review.md) explains every line.

## 4. Review your own plan

In a folder with your Terraform configuration:

```bash
terraform plan -out=tfplan
terraform show -json tfplan > plan.json
andesops scan --plan plan.json --format text --include-addresses
```

AndesOps only reads `plan.json`. It does not run Terraform, connect to your cloud or send
anything.

> [!WARNING]
> `tfplan` and `plan.json` can contain passwords and keys, even those that Terraform hides on the
> screen. Do not commit, publish or share them, and delete them when you finish.

## Next steps

- Put the review [in your pull requests](github-actions.md).
- Say what is [critical for your team](policies.md): `andesops init` asks you three questions.
- Was a warning wrong, missing or noisy? [Tell us](https://github.com/AndesOps/andesops/issues),
  with a synthetic example. It is what helps the project most.
