# Azure DevOps

The [Azure Pipelines template](https://github.com/AndesOps/andesops-azure-devops) reviews the plan
of a pull request in Azure Repos and writes the result as a comment.

> [!IMPORTANT]
> In a real organization we tested [the command](#without-connecting-github), which writes the review
> in the log and can block. The comment of the template was tested only against a simulated Azure
> DevOps, and the template has no release. Try it in a test project first and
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

## Without connecting GitHub

If you only need the review in the log, install AndesOps in your pipeline. It needs no connection, no
template and no permission to comment:

```yaml
trigger: none

pool:
  vmImage: ubuntu-latest

steps:
  - task: UsePythonVersion@0
    inputs:
      versionSpec: '3.12'
  # Sign in to your cloud provider here, with read-only access.
  - bash: |
      set -euo pipefail
      pip install andesops==0.1.0a10
      terraform init -input=false
      terraform plan -input=false -out="$AGENT_TEMPDIRECTORY/tfplan"
      terraform show -json "$AGENT_TEMPDIRECTORY/tfplan" > "$AGENT_TEMPDIRECTORY/plan.json"
      andesops scan --plan "$AGENT_TEMPDIRECTORY/plan.json" --format text --include-addresses --fail-on high
    displayName: Plan and review
```

Remove `--fail-on high` to review without blocking. To check the file that is installed, see
[how to use its hash](other-pipelines.md).

## All the parameters

They are in the
[template](https://github.com/AndesOps/andesops-azure-devops#parameters).
