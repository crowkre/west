# west

Test repository for **crowkre** — used to verify that commits are authored and pushed
with the correct identity.

| Item | Value |
|------|-------|
| Account | `crowkre` |
| Commit author | `crowkre <rachelso76@proton.me>` |
| Purpose | sanity check: push + author attribution |

Git identity is set **per-repository** (`.git/config` only), so the machine's global
identity is untouched:

```bash
git config user.name  "crowkre"
git config user.email "rachelso76@proton.me"
```

## Contents

- `hello.py` — tiny module used by the test
- `test_hello.py` — `unittest` suite (no third-party deps)
- `.github/workflows/ci.yml` — runs the test suite on every push

## Run the tests

```bash
python -m unittest -v
```
