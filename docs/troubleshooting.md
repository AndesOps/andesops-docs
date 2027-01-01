# Troubleshooting

## `Unsupported or missing Terraform JSON format version`

The file is not a plan in JSON. Convert the saved plan first:

```bash
terraform plan -out=tfplan
terraform show -json tfplan > plan.json
```

`terraform plan -json` writes something else: the log of the plan.

## My Terraform is older than 1.8

Its plans do not say whether they are complete, so the exit code is 3. If you did not use `-target`,
add `--opentofu`, which also works for those versions.

## `Unable to read or parse the plan`

The file does not exist or is not JSON. In GitHub Actions, check that `setup-terraform` uses
`terraform_wrapper: false`; otherwise its output can mix with the plan.

## Exit code 3 and the decision `indeterminate`

Terraform did not finish the plan, or it contains something that AndesOps does not support yet.
It is never counted as approved. Read the output of `terraform plan` first.

If OpenTofu made the plan, add `--opentofu`, or `opentofu: 'true'` in the action. See
[why](how-it-works.md#opentofu).

## `resource #6` instead of a name

Names are hidden by default. Add `--include-addresses`, or `include-addresses: 'true'` in the
action.

## "Its dependents cannot be determined"

The plan does not say what uses the resource. It can happen when a reference goes through a value
that Terraform does not export. AndesOps raises the level, and you have to find out.

## Everything is high

- If you are replacing a base resource, such as a network, it can be correct.
- If it is one planned change, use an [exception](policies.md#accept-a-planned-change).
- If a rule does not matter in one environment, [lower it there](policies.md#raise-or-lower-a-rule).
- If the warning is not useful, [tell us](https://github.com/AndesOps/andesops/issues) which rule
  and why. Too many warnings are a defect.

## Something important was not reported

Check [what it cannot see](how-it-works.md#what-it-cannot-see). If it should have been reported,
open an issue with a synthetic example. It is the most valuable report that we can receive.

## The comment does not appear in GitHub

- The workflow needs `pull-requests: write`.
- Pull requests from forks never get it. The review is in the job summary.
- The comment appears only in the `pull_request` event.

## A critical rule "matches no resource in this plan"

The pattern can be wrong, or the plan belongs to another environment. Compare it with the names
that the review shows with `--include-addresses`.
