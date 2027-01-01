# Other pipelines

AndesOps is a command, so any system that runs Python 3.12 can use it: GitLab CI, Jenkins or a
script. We have tested it in GitHub Actions and [Azure Pipelines](azure-devops.md#without-connecting-github);
the steps are the same.

```bash
set -euo pipefail

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# Install an exact version. With its hash, pip rejects any other file.
cat > "$work/requirements.txt" <<'EOF'
andesops==0.1.0a10 --hash=sha256:bbb767ecb6fe66fa2fe995cf217641ffe5890d08ab43fc064d5305e476c865f1
EOF
python3 -m venv "$work/venv"
"$work/venv/bin/pip" install --only-binary :all: --require-hashes -r "$work/requirements.txt"

# Plan and review.
terraform init -input=false
terraform plan -input=false -out="$work/tfplan"
terraform show -json "$work/tfplan" > "$work/plan.json"
"$work/venv/bin/andesops" scan --plan "$work/plan.json" --format text --include-addresses
```

A new version can have more rules, so update the version and its hash on purpose. The hash of the
`.whl` file is in the `SHA256SUMS` of each [release](https://github.com/AndesOps/andesops/releases).

## Block

Add `--fail-on high`, `--policy andesops.toml` or both to the last command.

| Exit code | Meaning | What the pipeline should do |
| --- | --- | --- |
| 0 | The review finished, or the policy passed | Continue |
| 2 | The policy blocks the plan | Stop |
| 3 | The plan or the policy could not be analyzed | Stop |

Treat every code other than 0 as a failure. An unreadable plan must never count as approved.

## Formats

| Option | Use |
| --- | --- |
| `--format text` | The log |
| `--format markdown` | A comment or a job summary |
| `--format json` | Another program; it is the default |

The fields of the JSON can change between alpha versions.
