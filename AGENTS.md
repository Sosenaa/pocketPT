# PocketPT project instructions

- The owner explicitly requires **gpt-4o-mini** for PocketPT API development and application AI calls (7 December 2026). Do not change the model, add another model, or introduce an automatic model upgrade/fallback unless the owner explicitly confirms that change. Historical evaluation files may contain other model names; they are not permission to use them.
- Live AI evaluations use real paid API credit. Keep them opt-in, require an explicit process spending cap, reserve for in-flight requests, and retain failed attempts. Prefer offline contract/regression checks during implementation. Never describe mocked checks as live AI evaluations or evidence of physical training outcomes.
- Preserve existing user data and dated food/training history. Keep synthetic users and evaluation databases isolated from production.
- Weekly training review defaults to holding the current prescription when recent actual results are incomplete. Missing logs alone must not call AI or progress the plan. Reported problems or changed constraints may justify review; incomplete results still cannot justify progression.
- Owner approved a temporary 20% calculated workout-duration tolerance on 7 December 2026. Keep requested minutes as the planning target; apply tolerance once to the smallest applicable session/day limit. Do not apply it to volume or load progression.
- Read pocketpt-mobile/AGENTS.md before mobile changes.
