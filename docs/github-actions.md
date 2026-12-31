# GitHub Actions

The [AndesOps action](https://github.com/AndesOps/andesops-action) reviews the plan of a pull
request and writes the result as a comment. Later runs update the same comment.

## 1. Add the workflow

Save it as `.github/workflows/terraform-review.yml`:

```yaml
name: Terraform review
on: pull_request

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: hashicorp/setup-terraform@v3
        with:
          terraform_wrapper: false
      # Sign in to your cloud provider here, with read-only access.
      - run: |
          terraform init -input=false
          terraform plan -input=false -out="$RUNNER_TEMP/tfplan"
          terraform show -json "$RUNNER_TEMP/tfplan" > "$RUNNER_TEMP/plan.json"
      - uses: AndesOps/andesops-action@v0.1.0-alpha.2
        with:
          plan: ${{ runner.temp }}/plan.json
          include-addresses: 'true'
```

`include-addresses` shows the names of your resources to everyone who can read the repository.
Leave it out in a public one.

## 2. Open a pull request

The comment appears when the job finishes. See
[a real one](https://github.com/AndesOps/andesops-labs/pull/9).

## 3. Block, when the team is ready

Add one of these inputs, or both:

```yaml
          fail-on: high
          policy: andesops.toml
```

The job fails after writing the comment, so the reason is always visible. To stop the merge too,
make the job a required check in the rules of the branch.

## Several environments

Give each review a name, so that each one has its own comment:

```yaml
      - uses: AndesOps/andesops-action@v0.1.0-alpha.2
        with:
          plan: ${{ runner.temp }}/prod.json
          name: prod
```

## OpenTofu

Use `tofu` instead of `terraform` in the steps above, and tell the action:

```yaml
          opentofu: 'true'
```

Do not use it if `-target` or `-exclude` limited the plan. The
[reason](how-it-works.md#opentofu) is a difference between both tools.

## Safety

- Give the job read-only access to the cloud. Planning runs code of the pull request, such as
  providers and external data sources.
- Prefer [OpenID Connect](https://docs.github.com/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect)
  to stored passwords.
- Pull requests from forks get no comment, because GitHub gives them a read-only token. The
  review stays in the job summary. Do not switch to `pull_request_target` to avoid it: code from
  a fork could use your credentials.
- Do not upload the plan as an artifact.

For a complete example with Azure, a manual approval and no stored passwords, see
[andesops-labs](https://github.com/AndesOps/andesops-labs/tree/main/azure). All the inputs are in
the [action](https://github.com/AndesOps/andesops-action#inputs).
