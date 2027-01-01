<p align="center">
  <img src="assets/banner.svg" alt="AndesOps Docs: from your first review to your own policy" width="100%">
</p>

<p align="center">
  <a href="docs/getting-started.md">Getting started</a> ·
  <a href="docs/reading-a-review.md">Reading a review</a> ·
  <a href="docs/github-actions.md">GitHub Actions</a> ·
  <a href="docs/policies.md">Policies</a> ·
  <a href="docs/troubleshooting.md">Troubleshooting</a>
</p>

# AndesOps Docs

[AndesOps](https://github.com/AndesOps/andesops) reads a Terraform plan and tells you what
changes, what depends on it and what to check before you approve it. These guides take you from
the first review to a pipeline with the rules of your team.

## Where to start

| I want to… | Guide | Time |
| --- | --- | --- |
| Try it now, without Terraform or a cloud account | [Getting started](docs/getting-started.md) | 5 minutes |
| Understand what a review says | [Reading a review](docs/reading-a-review.md) | 5 minutes |
| See reviews in my GitHub pull requests | [GitHub Actions](docs/github-actions.md) | 10 minutes |
| See reviews in Azure Repos | [Azure DevOps](docs/azure-devops.md) | 20 minutes |
| Use another CI system | [Other pipelines](docs/other-pipelines.md) | 10 minutes |
| Block some changes and mark what is critical | [Policies](docs/policies.md) | 10 minutes |
| Know who uses in Azure what I am going to delete | [Azure inventory](docs/azure-inventory.md) | 5 minutes |
| Know how it decides, and what it cannot see | [How it works](docs/how-it-works.md) | 5 minutes |
| Solve a problem | [Troubleshooting](docs/troubleshooting.md) | |

## The path we recommend

```mermaid
flowchart LR
    A[1. Try the example] --> B[2. Review your own plan]
    B --> C[3. Comment in pull requests]
    C --> D[4. Mark what is critical]
    D --> E[5. Block with a policy]
```

Start without blocking anything. When the team trusts the reviews, decide what must stop a
pipeline.

## Reference

The exact details live next to the code of the engine, so they always match it:

- [Rules](https://github.com/AndesOps/andesops/blob/main/docs/rules.md): why each one matters and what
  to do. Its exact conditions are in
  [review attention](https://github.com/AndesOps/andesops/blob/main/docs/risk-assessment.md).
- [Policy file](https://github.com/AndesOps/andesops/blob/main/docs/policy.md): every key.
- [Azure coverage](https://github.com/AndesOps/andesops/blob/main/docs/azure-coverage.md): the
  resource types that are recognized.

## About these guides

They describe AndesOps `v0.1.0-alpha.10` and the action `v0.1.0-alpha.4`. The reviews and policies
shown here are checked against that version on every change.

Something is wrong or hard to follow? [Open an issue](https://github.com/AndesOps/andesops-docs/issues),
in English or Spanish.

## License

[Apache License 2.0](LICENSE). You can use, change and share it, also in a company. If you
share it, include the license, keep the notices and say which files you changed. It comes without
warranty.
