# Save My Tokens

An agent skill that checks what already works before spending tokens building it again.

Ask for a map of your branches and the agent might find a working map behind an old menu link. If the locations are out of date, it can refresh the data and check the markers while leaving the map itself alone.

[Download the .skill package](save-my-tokens.skill) · [Read the instructions](skills/save-my-tokens/SKILL.md)

## Install

Choose one method.

- **Package** — Download the raw `save-my-tokens.skill` file and import it in a client that supports this format.
- **Folder** — Copy [skills/save-my-tokens](skills/save-my-tokens/) into your agent’s skills directory. Keep the folder name and its `SKILL.md` together.

The skill contains instructions only. It needs no runtime dependencies, API keys or background services. It can search only the sources your agent can access.

## Try it

> Use save-my-tokens to add a CSV export to the orders page. Check what we already have, complete any missing pieces and verify the download.

A working export may already exist. If only the endpoint exists, the agent can connect the button and test the file. If neither exists, it can check existing dependencies before writing an exporter.

## How it limits extra work

- For a small edit, check the immediate context.
- For larger tasks, follow known links and inspect names and short excerpts first. Start with at most two strong candidates.
- Verify each requirement. Reuse working parts, refresh stale outputs and resume unfinished work.
- Stop searching when further investigation is likely to cost more than it saves. Build the remaining pieces and check the result.

Searching also uses tokens. Savings depend on the task, the available tools and how much relevant work already exists. No fixed reduction is guaranteed.

## Maintain the package

Edit [SKILL.md](skills/save-my-tokens/SKILL.md), then run the following from the repository root with Python 3.

```sh
python3 package.py
```

The script rebuilds and checks the ZIP-format `.skill` file. Include the updated source and package together in each release.

## Licence and responsible use

Released under the [MIT License](LICENSE). Keep the copyright and permission notices with copies or substantial portions of this work.

Review proposed changes before running unfamiliar code or applying changes to live systems. Check the licences of any third-party material your agent finds. The MIT licence for this skill covers only this project.
