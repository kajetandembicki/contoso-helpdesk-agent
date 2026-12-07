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
