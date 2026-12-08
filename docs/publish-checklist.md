# Publish checklist

## Protections on this repository

| Protection | Since |
| --- | --- |
| Ruleset `protect-main`: pull request required (0 approvals, squash only), signed commits, no force-pushes, no deletions | 2026-12-07 |
| Secret Protection with push protection | 2026-12-07 |
| Private vulnerability reporting | 2026-12-07 |
| Dependency graph and Dependabot alerts | 2026-12-07 |
| CodeQL default setup | step 6 |
| Required status check `ci / checks` | step 7 |

## Before every push

- [ ] `git status` shows only the files I meant to change
- [ ] gitleaks is clean (pre-commit hook from step 6)
- [ ] Fictional company only: no client names, systems, designs, IP addresses or internal terms
- [ ] No real names, emails or addresses (`.example` domains only)
- [ ] The README says which parts were AI-assisted

## Switched on 2026-12-08
- CodeQL code scanning (default setup)
- Required status check `checks` in the `protect-main` ruleset
- Actions must be pinned to a full-length commit SHA (Settings → Actions → General)

## Pinned by hand (Dependabot doesn't update these)
- gitleaks container in `.github/workflows/ci.yml`: `ghcr.io/gitleaks/gitleaks:v8.30.1@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f`. When Dependabot moves the gitleaks hook to a new version, re-pin this to the same version: `docker pull ghcr.io/gitleaks/gitleaks:<tag>` and copy the `Digest:` line.
- gitleaks pre-commit hook: v8.30.1 isn't on gitleaks' main branch, so `pre-commit autoupdate` would pick v8.30.0. Pin it by hand with `git ls-remote`.
