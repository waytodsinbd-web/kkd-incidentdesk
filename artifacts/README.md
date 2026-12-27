# Finished files of the practice lessons

One folder per practice lesson that adds files to the repository. Each folder holds the files as they are at the end of
that lesson, at the same paths as in your copy. Use them when you lose your place, when a file in your copy does not
work, or when you follow the course without Copilot cloud agent.

To use a file, copy it into your copy of incidentdesk at the same path. For example,
`2-3-agent-ready-issue/.github/ISSUE_TEMPLATE/agent-task.yml` goes to `.github/ISSUE_TEMPLATE/agent-task.yml`. Copy only
the files of the lesson you are on: later lessons change some of them.

Nothing in this folder runs. GitHub reads workflows, issue forms, CODEOWNERS and agent profiles only from the
repository's own `.github` folder, not from here.

| Lesson | Folder | Files |
| --- | --- | --- |
| How Copilot Cloud Agent Works: Its First Issue, Session Log and Instructions | `1-7-first-run` | `.github/copilot-instructions.md` |
| An Agent-Ready Issue: Inputs, Outputs and Success Criteria for #12 | `2-3-agent-ready-issue` | `.github/ISSUE_TEMPLATE/agent-task.yml` |
| A Planner Agent That Cannot Execute Writes a Structured Plan for #12 | `2-5-planner-agent` | `.github/agents/planner.agent.md`, `docs/plans/12.md` |
| Validating the Plan and Holding the Merge Until a Person Approves | `2-6-validating-the-plan` | `.github/workflows/plan-check.yml`, `.github/CODEOWNERS` (put your GitHub username in place of `@your-github-handle`) |
| Custom Agent Profiles: a Test-Writer Agent with Its Own Instructions and Tools | `3-2-test-writer-agent` | `.github/agents/test-writer.agent.md` |
| Tool Permissions per Agent: What It Can Call vs What It Should Call | `3-3-security-reviewer-agent` | `.github/agents/security-reviewer.agent.md` |
| copilot-setup-steps.yml and the Firewall: an Environment Where Tests Can Run | `4-2-copilot-setup-steps` | `.github/workflows/copilot-setup-steps.yml` |
| A Workflow That Calls the Agent: Copilot CLI with the Built-In GITHUB_TOKEN | `4-4-workflow-calls-the-agent` | `.github/workflows/explain-failed-tests.yml` |
| Scoping Memory to the Task: Path-Specific Instructions and Copilot Memory | `5-2-path-specific-instructions` | `.github/instructions/migration.instructions.md` |
| Sessions of #24: a Plan File and a Progress Log Carry the Migration | `5-3-plan-and-progress-log` | `docs/plans/24.md`, `docs/progress/24.md`, `docs/decisions.md` (written by the agent in our run), `scripts/test.sh` (the team's test script, added just before this lesson; run it with `sh scripts/test.sh`) |
| Replacing the Test-Writer Mid-Epic, and Retiring the Old One on the Record | `7-9-replacing-the-test-writer` | `.github/agents/test-writer.agent.md` (the new version), `.github/agents/docs-writer.agent.md`, `docs/plans/44.md`, `docs/plans/94.md`, `docs/mobile-api.md` |
| Push Protection and Copilot Hooks: a Secret, a Command, a Config Change Stopped | `8-4-1-copilot-hooks` | `.github/hooks/guard.json`, `.github/hooks/guard.sh` |
| Least Privilege: Workflow Tokens, the Agent's Own Access, and OIDC | `8-5-oidc-workflow` | `.github/workflows/democloud-identity.yml` |
| A Controlled Path for #47: a Production Environment the Agent Cannot Pass | `8-6-production-environment` | `.github/workflows/deploy.yml` |

Plans, progress logs and documents written by an agent are the ones from our recorded run. Your agent writes its own,
and they will differ in wording.

The recorded runs themselves (issues, pull requests, Copilot session logs) are in the public copy of the repository
where the course was recorded: https://github.com/termidy/demosoft-incidentdesk-v2

## Catch-up tags

A tag holds the whole repository as it was before or after a lesson in our recorded run. In your copy, run
`python3 scripts/catchup.py <tag>`, for example `python3 scripts/catchup.py c1-1-3-2-before`. It replaces files only and
saves yours in `.backup/` first. The two tags of a lesson are the same when the lesson changes no file on `main`: its work
is an issue, a pull request or a setting. Section 9 has only its start and end: "Your Agent Team at Work" goes from one
to the other, and the five broken workflow files belong on a branch of their own.

| Section | Lesson | Before | After |
| --- | --- | --- | --- |
| 1 | The whole section | `c1-s1-start` | `c1-s1-end` |
| 1 | Setup: Your Copy of incidentdesk, Letting the Agent Open Pull Requests | `c1-1-1-5-before` | `c1-1-1-5-after` |
| 1 | How Copilot Cloud Agent Works: Its First Issue, Session Log and Instructions | `c1-1-1-7-before` | `c1-1-1-7-after` |
| 2 | The whole section | `c1-s2-start` | `c1-s2-end` |
| 2 | An Agent-Ready Issue for the Night-Priority Bug: Inputs, Outputs, Checks | `c1-1-2-3-before` | `c1-1-2-3-after` |
| 2 | A Planner Agent That Cannot Execute Writes a Plan for the Night-Priority Bug | `c1-1-2-5-before` | `c1-1-2-5-after` |
| 2 | Validating the Plan and Holding the Merge Until a Person Approves | `c1-1-2-6-before` | `c1-1-2-6-after` |
| 2 | Autonomy You Can Inspect: the Session, Commits and Pull Request of the Bug Fix | `c1-1-2-7-before` | `c1-1-2-7-after` |
| 3 | The whole section | `c1-s3-start` | `c1-s3-end` |
| 3 | Custom Agent Profiles: a Test-Writer Agent with Its Own Instructions and Tools | `c1-1-3-2-before` | `c1-1-3-2-after` |
| 3 | Tool Permissions per Agent: What It Can Call vs What It Should Call | `c1-1-3-3-before` | `c1-1-3-3-after` |
| 3 | Adding an MCP Server to an Agent: the IncidentDesk Server for Postmortem Export | `c1-1-3-5-before` | `c1-1-3-5-after` |
| 3 | The GitHub Remote MCP Server: Toolsets, Read-Only Access and Its Token | `c1-1-3-6-before` | `c1-1-3-6-after` |
| 4 | The whole section | `c1-s4-start` | `c1-s4-end` |
| 4 | copilot-setup-steps.yml and the Firewall: an Environment Where Tests Can Run | `c1-1-4-2-before` | `c1-1-4-2-after` |
| 4 | A Workflow That Calls the Agent: Copilot CLI with the Built-In GITHUB_TOKEN | `c1-1-4-4-before` | `c1-1-4-4-after` |
| 4 | Workflow YAML You Will Complete: Triggers, Jobs, Needs and Permissions | `c1-1-4-5-before` | `c1-1-4-5-after` |
| 4 | Error Handling and Bounded Retries: a Failed Agent Run That Stops Cleanly | `c1-1-4-7-before` | `c1-1-4-7-after` |
| 4 | Rollback and Escalation: Revert the Agent's Merge, Hand the Issue to a Person | `c1-1-4-7_1-before` | `c1-1-4-7_1-after` |
| 5 | The whole section | `c1-s5-start` | `c1-s5-end` |
| 5 | Scoping Memory to the Task: Path-Specific Instructions and Copilot Memory | `c1-1-5-2-before` | `c1-1-5-2-after` |
| 5 | The Time-Zone Migration Across Sessions: a Plan File and a Progress Log | `c1-1-5-3-before` | `c1-1-5-3-after` |
| 6 | The whole section | `c1-s6-start` | `c1-s6-end` |
| 6 | The Test-Writer's Pull Request for the SLA Tests: Tests and Coverage as Signals | `c1-1-6-3-before` | `c1-1-6-3-after` |
| 6 | Reading a Failed Run: Session Log, Plan, Workflow Logs and Artifacts | `c1-1-6-4-before` | `c1-1-6-4-after` |
| 6 | Tuning I: Revise the Instructions, the Workflow or the Constraints | `c1-1-6-6-before` | `c1-1-6-6-after` |
| 6 | Before and After: Three Runs Each Show Whether the Tuning Worked | `c1-1-6-8-before` | `c1-1-6-8-after` |
| 7 | The whole section | `c1-s7-start` | `c1-s7-end` |
| 7 | Isolation for Parallel Agents: One Sub-Issue, One Branch, One Session Each | `c1-1-7-3-before` | `c1-1-7-3-after` |
| 7 | Conflicts: Overlapping Changes, Duplicated Work, Contradictory Outputs | `c1-1-7-4-before` | `c1-1-7-4-after` |
| 7 | Replacing the Test-Writer Mid-Epic, and Retiring the Old One on the Record | `c1-1-7-9-before` | `c1-1-7-9-after` |
| 8 | The whole section | `c1-s8-start` | `c1-s8-end` |
| 8 | Rulesets and Branch Protection Around the Agent's Branches | `c1-1-8-4-before` | `c1-1-8-4-after` |
| 8 | Push Protection and Copilot Hooks: a Secret, a Command, a Config Change Stopped | `c1-1-8-4_1-before` | `c1-1-8-4_1-after` |
| 8 | Least Privilege: Workflow Tokens, the Agent's Own Access, and OIDC | `c1-1-8-5-before` | `c1-1-8-5-after` |
| 8 | A Controlled Path for a Production Setting Change the Agent Cannot Pass | `c1-1-8-6-before` | `c1-1-8-6-after` |
| 9 | The whole section | `c1-s9-start` | `c1-s9-end` |
