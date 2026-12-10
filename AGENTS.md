# Fundamental Software Engineering — Agent Rules

Keep this file at the repository root.

**Mastery-courses recheck exception — effective 2026-12-10, until the owner changes it.**
In this repository, only slices S1 and S2 of the `mastery/` plan get the
separate post-merge recheck session. From S3 on, each unit build session starts with
the bounded start check in `mastery/PLAN.md` §7: previous PR reachable from `develop`,
CI green there, `fundamental/` unchanged. It records the result in
`mastery/BUILD-LOG.md`, and stops if any check fails. The reason: unit slices are self-contained content
that prove themselves through acceptance tests that fail first and then pass.
