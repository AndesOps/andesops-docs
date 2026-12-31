# Azure DevOps

The [Azure Pipelines template](https://github.com/AndesOps/andesops-azure-devops) reviews the plan
of a pull request in Azure Repos and writes the result as a comment.

> [!IMPORTANT]
> The template was tested against a simulated Azure DevOps, not yet in a real organization, and it
> has no release. Try it in a test project first and
> [tell us how it went](https://github.com/AndesOps/andesops-azure-devops/issues).

## 1. Connect GitHub

In **Project settings → Service connections**, create a GitHub connection. Azure Pipelines needs
one to read a template from GitHub, even if the repository is public.

## 2. Add the pipeline

```yaml
trigger: none

resources:
  repositories:
    - repository: andesops
      type: github
      name: AndesOps/andesops-azure-devops
      endpoint: YOUR_GITHUB_CONNECTION
      ref: refs/heads/main

pool:
  vmImage: ubuntu-latest

steps:
  # Sign in to your cloud provider here, with read-only access.
  - bash: |
      set -euo pipefail
      terraform init -input=false
      terraform plan -input=false -out="$AGENT_TEMPDIRECTORY/tfplan"
      terraform show -json "$AGENT_TEMPDIRECTORY/tfplan" > "$AGENT_TEMPDIRECTORY/plan.json"
    displayName: Terraform plan
  - template: review.yml@andesops
    parameters:
      plan: $(Agent.TempDirectory)/plan.json
```

The agent needs Terraform. If the image does not include it, install it in a previous step.

## 3. Allow the comment

In **Project settings → Repositories → Security**, choose the build service of the project and
allow **Contribute to pull requests**.

## 4. Run it in every pull request

In the policies of the main branch, add a **build validation** with this pipeline. Azure Repos
ignores the `pr` section of a YAML file.

## 5. Block, when the team is ready

Add `failOn: high` or `policy: andesops.toml` to the parameters, and make the build validation
required.

All the parameters are in the
[template](https://github.com/AndesOps/andesops-azure-devops#parameters).
