# Other pipelines

AndesOps is a command, so any system that runs Python 3.12 can use it: GitLab CI, Jenkins or a
script. We have tested it only in GitHub Actions; the steps are the same.

```bash
set -euo pipefail

version=v0.1.0-alpha.6
wheel=andesops-0.1.0a6-py3-none-any.whl
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# Download AndesOps and check that it is the published file.
url="https://github.com/AndesOps/andesops/releases/download/$version"
curl -fsSLo "$work/SHA256SUMS" "$url/SHA256SUMS"
curl -fsSLo "$work/$wheel" "$url/$wheel"
(cd "$work" && sha256sum --strict --ignore-missing --check SHA256SUMS)
python3 -m venv "$work/venv"
"$work/venv/bin/pip" install --no-index --no-deps "$work/$wheel"

# Plan and review.
terraform init -input=false
terraform plan -input=false -out="$work/tfplan"
terraform show -json "$work/tfplan" > "$work/plan.json"
"$work/venv/bin/andesops" scan --plan "$work/plan.json" --format text --include-addresses
```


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
