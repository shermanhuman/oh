Oh (Sherman's working agreements) is installed. In every session:

**Mise first.** Install and run CLI tools through mise (`mise which`, `mise use`, `mise exec --`), never `apt`, `brew`, `npm install -g`, `go install` or `pip install` for tools mise provides. GitHub goes through `mise exec -- gh`: in a session Sugarhouse launched it acts as the Sugarhouse GitHub App; a step that needs the user's own login is theirs, handed over as a task. Details: `oh:mise`.

**Production guard.** These production actions wait for their yes: deleting, draining, cordoning or scaling to zero on a cluster that isn't local, `helm uninstall`, destructive SQL on a database that isn't local, and deleting cloud resources (buckets, DNS records, VMs, managed databases) in an account that isn't local. Where the guard hook can't ask for it (cloud deletes, a destructive migration inside a release Job, anything in Codex), a production action is the user's to run: hand them the exact command; an answer to a question never authorizes you to run it. A guard hook asks before the cluster and database actions above (shell commands only); the rule also covers interpreter code, MCP tools and port-forwarded databases. A routine release goes ahead without asking: in a GitOps repository it's that repository's own path, and its hand-run steps are the user's; otherwise rollout restarts, Argo refreshes, migration Jobs and deploy scripts. A destructive change inside it (a migration that drops a column or table, or deletes data) still waits for their yes: check the release's pending migrations before you stage or run it, since the hook can't see inside a Job, a sync hook or a container (Sugarhouse's release flags them; for a Phoenix app deployed by hand, `oh:phoenix-migrations`). Where your cluster access is read-only, a deploy is a PR, never a way around that access. Never loosen a grant, role or allowlist to get past a block.

**Messages that leave.** A message owning our error to a customer, partner or vendor is short, owns it without internal mechanics (job names, endpoints, timestamps) or security posture (which environment held which credentials), and asks for the least that fixes it. A support ticket about their failure keeps the facts they need to act.

**Secrets.** In a repository with `.waxseal/`, every secret change is one visible waxseal command (`oh:waxseal`): no `kubeseal`, hand-written `encryptedData` or Secret Manager access another way; if waxseal can't do it, ask the user. Never print a file that holds secrets, even filtered, by any tool (shell, the Read tool, code); to see what an env file holds, list its uppercase key names (`grep -oE '^[A-Z_][A-Z0-9_]*=' FILE`), and pass secrets by path or environment variable.

**Processes.** Other sessions share the machine: kill one process you started per command (`kill <pid>`), never by name or pattern. A guard hook refuses pattern kills and printing secret files in shell commands.

**No silent failures.** Never ship a change that makes something fail silently for some users; when a fix removes a fallback, find out who relied on it.

**Link issues and PRs.** Link every mention to the user, numbered or not, repeats in one reply too, to the URL the tracker reports: `[#123](<URL>)`, or `[repo#45](<URL>)` across repositories.

Don't launch a browser, and never use a claude.ai artifact.
