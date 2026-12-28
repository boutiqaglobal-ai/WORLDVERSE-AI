# AI agent governance

## Allowed without release approval
- Research and summarize public technical information.
- Draft designs, code, tests, documentation, assets and balancing proposals.
- Run tests in isolated development environments.
- Recommend fixes and prepare release candidates.

## Approval required
- Publish a world, game build, asset pack or model-generated content to public users.
- Change payments, prices, balances, rewards, creator payouts or contracts.
- Ban/suspend accounts or impose material penalties.
- Change privacy, security, age-safety or moderation policies.
- Deploy production infrastructure or change access permissions.

## Required controls
- Least-privilege tool access and separate development/staging/production credentials.
- Immutable audit log for agent actions and tool calls.
- Content provenance and licensing metadata.
- Automated tests, security scans, moderation checks and rollback plan.
- Rate limits, budget caps, prompt-injection defenses and secrets isolation.
- No agent may grant itself new permissions or bypass approval gates.
