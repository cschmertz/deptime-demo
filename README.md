# DepTime demo

A small Python project that shows [DepTime](https://github.com/cschmertz/deptime)'s GitHub Action on a dependency
update.

`app/server.py` is a tiny MCP server that calls an API through a proxy. [Pull request #1](https://github.com/cschmertz/deptime-demo/pull/1)
updates httpx from 0.27.2 to 0.28.1 and mcp from 1.26.0 to 2.3.0, as Dependabot would. Both updates break this
code, and the check says where:

- **upgrade-check** runs the action: it fails the check, marks each broken line and writes the report to the job
  summary.
- **upgrade-check-comment** posts that report on the pull request. This part is optional; see
  [the setup guide](https://github.com/cschmertz/deptime/blob/main/docs/github-action.md#posting-the-report-as-a-comment-optional).

The pull request stays open on purpose.
