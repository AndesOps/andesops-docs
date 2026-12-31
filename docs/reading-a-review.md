# Reading a review

This review is about a plan that removes a network security group and its association to a
subnet:

<!-- review: remove-nsg.plan.json --include-addresses -->
```text
AndesOps change review

  Overall attention: HIGH
  Changes: 1 high, 1 medium, 0 low

HIGH
  - azurerm_subnet_network_security_group_association.app: delete
    Controls network traffic or name resolution and will be deleted. [AO-AZURE-002]
    Will be deleted; no dependents were observed. [AO-RISK-003]
    Cause: It is no longer in the configuration.
    Check: Confirm what will filter, route or resolve this traffic afterwards.
    Check: Confirm that nothing outside this configuration uses it.

MEDIUM
  - azurerm_network_security_group.app: delete
    Will be deleted; everything that depends on it is also deleted. [AO-RISK-003]
    Cause: It is no longer in the configuration.
    Check: Confirm that nothing outside this configuration uses it.

Decision: ADVISORY (nothing selected to block)
```

## The summary

**Overall attention** is the highest level of the plan. **Changes** counts how many there are at
each level.

| Level | Meaning | What to do |
| --- | --- | --- |
| 🔴\&nbsp;High | It can interrupt a service, lose data or open access | Stop and answer each check before approving |
| 🟠\&nbsp;Medium | It can affect something in use, or a protection | Review it and approve if it is expected |
| 🟢\&nbsp;Low | Usually expected: something new, tags, an update that nothing depends on | Read it quickly |

The level is a priority, given by published rules. It is not a probability, and low does not mean
safe.

## Each change

| Part | Meaning |
| --- | --- |
| `azurerm_…association.app: delete` | The resource and what Terraform will do with it |
| `Controls network traffic… [AO-AZURE-002]` | Why it needs attention, and the rule that says so |
| `Cause:` | Why Terraform deletes or replaces it |
| `Check:` | What to answer before approving |

There can be several reasons. The first one decides the level.

In the example, deleting the association is the dangerous part, because the subnet stays without
its filter. Deleting the group itself is medium: nothing uses it any more.

## Words that matter

- **replace (delete first):** Terraform deletes the resource and creates another one. There is a
  moment without it, and what it stored is not copied.
- **replace (create first):** the new one exists before the old one is deleted. The interruption
  is usually shorter.
- **3 resources depend on it:** AndesOps found them in the plan, directly or through others.
- **no dependents were observed:** nothing *in this plan* uses it. An application or another
  Terraform project still could.
- **cannot be determined:** the plan does not say enough. AndesOps raises the level instead of
  assuming that all is well.
- **resource #6:** names are hidden. Add `--include-addresses` to show them.

## The decision

| Decision | Meaning |
| --- | --- |
| `ADVISORY` | Nothing was selected to block. A person decides |
| `PASSED` | The policy of the team allows the plan. It does not certify that it is safe |
| `BLOCKED` | The policy stops the plan, and the pipeline fails |

Next: [say what is critical and what blocks](policies.md).
