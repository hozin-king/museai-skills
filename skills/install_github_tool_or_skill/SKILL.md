# Install a Tool or Skill From a Link

## Read the link before installing anything

- Open the exact link the user gave, whether a repository, a shared Drive folder or file, or a zip, and read its README, license and latest release or commit before describing it. A bare link is a request to look, not yet permission to install.

- Inventory what the package actually contains before calling it a skill. A folder holding only a library and a reference video, or only documentation for an external service, is not the working skill its name suggests, and the report should say what is really there.

- Check whether the core of the package is source code or a closed binary, and which operating system and processor that binary was built for. A binary built for a phone or another processor will not run here however cleanly it installs, and without source there is nothing to port, so say that before installing and offer a clean rewrite of the same functions as the separate thing it is.

- Open a shared Drive folder link in the live browser when a plain page read returns no file list. Drive folder pages often give a text fetch nothing to extract, and that empty read proves nothing about the folder, so list the files in the browser before reporting the contents as unknown.

- Explain in plain words what the project does, what it does not do, whether it needs an account, key or paid license, and how it would be used here. Offer installing it as one clear choice beside explaining it or trying it once.

- Search with `muse.skill_search` and `muse.connector_search` before installing, so an existing skill or connector that already covers the job is not duplicated under a new name.

## Inspect and pin what will run

- Pin what you install and record it in the saved doc: the version or commit for a repository, or the source link and file hash for a Drive folder or zip with no version. An unpinned install cannot be reproduced or checked later.

- Read the install instructions, package scripts, dependencies and permissions before running them. Installing a package grants it no credentials, and install scripts from an unfamiliar package deserve the same caution as any other code from outside.

- Keep the license and notice files that came with the project beside the installed copy. Adapt paths and commands written for another agent or another machine instead of copying them unchanged, since a path that existed there may not exist here.

- Install into the persistent workspace. Put a skill pack under `~/workspace/custom-skills/<name>/`, a local tool or connector under `~/workspace/custom-connectors/custom.<provider>/`, and large supporting programs under `~/workspace/tools/`.

- Check the runtime the core output needs against this machine before promising that output. Look for a GPU, WebGL or a working headless browser, a desktop app, a large download, an external paid service or credits, and commands that write outside the workspace. A package that warns against cloud machines or renders only on the user's own computer will not become usable here by installing cleanly, and that limit belongs in the explanation before the install, not after a failed example.

- Note any command that writes outside the workspace or spends credits in the installed doc, gated on the user asking for that step explicitly. Installing a package never connects its paid service or spends its credits.

## Write the descriptor as part of the install

- Give every installed skill a `skill.yaml` beside its `SKILL.md`, written from the template at `/opt/muse/skills/custom-connector-setup/templates/skill/skill.yaml`. Set a snake_case name matching the folder, a plain title, a one sentence description naming the outcome and when to use it, a category and the prompt inclusion choice.

- Give every installed connector a `connector.yaml` beside its `CONNECTOR.md`, written from the template at `/opt/muse/skills/custom-connector-setup/templates/connector/connector.yaml`. Set the id to match the folder, the service title, a one sentence description, aliases people may search by, the prompt inclusion choice, and `require_auth` to false for a local tool that needs no credential.

- Treat a missing descriptor as an unfinished install. Frontmatter in a copied `SKILL.md` alone leaves search showing little more than the skill name, and a connector folder without `connector.yaml` is not found by search at all and can surface as a catalog error on unrelated searches.

- Rewrite copied skill files into the Muse format when they arrive in another agent format, keeping their method and helper scripts.

## Verify function and discovery before reporting

- Run one harmless command that proves the install works, such as a help flag, a health or doctor check, or a bundled helper on sample input. Verify a publisher checksum when one is provided, and say so only when it actually matched.

- Smoke test the core output at the smallest size that proves it, such as one rendered frame or a few seconds at low resolution, before reporting the install as usable or promising an example. Dependencies installing and checks passing do not prove a render path that needs WebGL, a GPU or a headless browser works on this machine.

- When the smoke test fails for a named runtime reason, stop retrying flag combinations that fail the same way. Separate what is usable here, such as planning, scripts or storyboards, from what needs another machine or a paid service, and label any fallback output, such as a CPU or pseudo version, as a different quality from the package's real output.

- Search for the result the way a later session would. Use `muse.skill_search` for an installed skill and `muse.connector_search` for an installed connector, by name and by the words of the task it serves, and confirm it is found with its real description and no catalog error.

- Fix the descriptor and search again when discovery fails. Do not report the install as ready while later sessions cannot find it.

- Record what could not be installed and why, such as a commercial tool that needs its own license, a component the caller must supply, or a missing system package. Stop retrying an install route that already failed for a named reason, and do not invent a source for a component the project does not provide.

## Report the finished install

- Lead with what is ready and usable here, then give the pinned version or commit, where it lives, what you verified and what remains unavailable. Installed is not the same as usable, so name that difference in the first sentence when the core output could not run. Keep the explanation in plain words and end with one concrete next step the user can accept or decline.

- Name any empty template the user still needs to fill, such as a voice or profile file, instead of implying the install is fully personalised already.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GitHub](https://github.com/) for the repository the user linked, and the shared folder or file page for a Drive link. Carry the exact URL the user gave into the browser task or page read, and verify any download actually landed in the workspace before treating the package as in hand.

## Alternatives for better results

- Reserve a permanent install for work that will recur. A single task is often better served by explaining the project or running it once.

- Prefer an official release package with a published checksum over building from source when both give the same version. Choose source when the user asked for a specific commit or the package does not cover this platform.
