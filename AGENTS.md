# AGENTS.md — jaximus-prime

Project instructions for AI coding agents working in `jaximus-prime` (Deep Learning with JAX: JIT, XLA, Optax, Haiku, Flax, and scientific ML applications).

## Size & Maintenance Budget
- Keep this file **under 4–8 KB** (ideally 40–150 lines). Hard tool-chain caps are typically **32 KiB**, but adherence degrades well before that.
- Store detailed notes, architecture maps, and session history in linked files rather than inline here.
- When a topic grows large, place a scoped `AGENTS.md` in the relevant subdirectory.

## Navigation & State Files
- **Repository map:** [index.md](./index.md) — update when adding or reorganizing major directories or notebooks/modules.
- **Change & session log:** [log.md](./log.md) — append dated entries for meaningful milestones, experiments, or structural changes.

## Repository Conventions
- **Canonical repo name:** `jaximus-prime` (renamed from `jaximus_prime`).
- **Local path:** `/Users/briankarlberg/src/jaximus-prime`.
- **Git workflow:** Commit small, focused changes with clear messages. Do not rewrite published history on `main` without explicit approval.
- **Python / JAX:** Prefer functional, pure-JAX patterns (`jax.jit`, `jax.vmap`, `jax.grad`, explicit PRNG keys). Avoid mutating arrays in place.
