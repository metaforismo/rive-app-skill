# Contributing

Keep the skill precise, source-backed, and economical with context.

1. Open the official [Rive documentation index](https://rive.app/docs/llms.txt) and the exact canonical page for the feature.
2. Distinguish current, legacy, deprecated, experimental, Early Access, desktop-only, plan-gated, and renderer-dependent behavior.
3. Put core operating rules in `SKILL.md`; put detailed domain guidance in one directly linked reference.
4. Avoid duplicating the same guidance across files.
5. Write imperative instructions for the agent using the skill.
6. Update the verification date in `official-sources.md` when refreshing volatile claims.
7. Run `python3 tests/validate_skill.py` and the canonical `quick_validate.py` when available.

For behavior changes, include a realistic prompt and describe the expected evidence. Do not commit user files, account details, credentials, exported private `.riv` files, or screenshots containing personal workspace information.
