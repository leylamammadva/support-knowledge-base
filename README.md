# Support Knowledge Base

[![checks](https://github.com/leylamammadva/support-knowledge-base/actions/workflows/tests.yml/badge.svg)](https://github.com/leylamammadva/support-knowledge-base/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A small technical-support knowledge base written in the Knowledge-Centered Support (KCS) style: troubleshooting articles for Windows, networking, browsers, certificates and SQL Server connectivity, plus the working guides around them (escalation, ticket documentation, customer communication).

Every article follows one template, and a lint script plus CI check the structure on every push, so the base stays consistent as it grows.

> The articles describe general, widely documented troubleshooting steps and contain no customer data. They are not the documentation of any specific product. For SQL-based investigations see the companion project [sql-troubleshooting-casebook](https://github.com/leylamammadva/sql-troubleshooting-casebook).

## Articles

| ID | Article | Area |
|---|---|---|
| KB-001 | [Cannot reach a web application](articles/KB-001-cannot-reach-web-application.md) | DNS, connectivity, ports |
| KB-002 | [Application is slow](articles/KB-002-application-slow.md) | Device vs network vs server |
| KB-003 | [User cannot log in](articles/KB-003-login-fails.md) | Accounts, MFA |
| KB-004 | [Browser problems](articles/KB-004-browser-issues.md) | Cache, extensions, HAR |
| KB-005 | [A Windows service is stopped or will not start](articles/KB-005-windows-service-not-running.md) | Windows services |
| KB-006 | [Disk space is low or full](articles/KB-006-disk-space-low.md) | Windows storage |
| KB-007 | ["Access is denied" on a file or share](articles/KB-007-permission-denied.md) | NTFS and share permissions |
| KB-008 | [Certificate warning in the browser](articles/KB-008-certificate-errors.md) | HTTPS certificates |
| KB-009 | [Application cannot connect to SQL Server](articles/KB-009-database-connection-fails.md) | SQL Server connectivity |

## Guides

- [Working with the knowledge base (KCS)](docs/kcs-workflow.md): search, use, fix, flag, create.
- [Escalation and swarming guide](docs/escalation-guide.md): what an escalation must contain, with an example.
- [Ticket documentation](docs/ticket-documentation.md): poor vs good notes, and a closing checklist.
- [Customer communication](docs/customer-communication.md): structure of a reply, phrases, bad news.
- [Article template](templates/article-template.md)

## Article structure

Each article has front matter (`id`, `title`, `applies_to`, `status`, `last_reviewed`, `related`) and six sections: **Symptom, Environment, Cause, Resolution, Verify, Escalate when.**

## Checks

```bash
pip install -r requirements-dev.txt
python scripts/lint_kb.py    # structure of every article
pytest -q                    # tests for the linter and for this knowledge base
```

The linter checks: required front matter, unique ids that match the file names, valid status and date, all six sections, a numbered Resolution, related links that point to existing articles, and that this README lists every article.

## Limitations

- The commands were written from standard Windows, PowerShell and SQL Server behaviour. Check them in your environment before using them on a production system.
- Articles are written in a neutral voice. In a real team they would be reviewed by a second person before moving from Draft to Published.

## License

MIT, see [LICENSE](LICENSE).
