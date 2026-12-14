"""Mount the reviewed hypertrophy lifecycle inside PocketPT's existing API.

This adapter reuses the normal mobile bearer authentication and the normal
users.db. The separate loopback preview factory remains available to synthetic
tests until alpha records have been safely archived and the old preview retired.
"""
from contextlib import closing
from functools import wraps
import logging
import os
from secrets import token_urlsafe

from .shared_store import SharedDatabaseStore
from .http import create_preview

PREFIX = "/api/coaching/hypertrophy"


def mount(app, store, owner_id, *, enabled=False, acceptance=False, generation=False):
    with closing(store.connect()) as con:
        user_exists = con.execute("SELECT 1 FROM users WHERE id=?", (owner_id,)).fetchone()
        schema_exists = con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='alpha_state'").fetchone()
        state_exists = con.execute("SELECT 1 FROM alpha_state WHERE owner_id=?", (owner_id,)).fetchone() if schema_exists else None
    if not user_exists or not schema_exists or not state_exists:
        raise ValueError("Explicitly install the experimental coaching schema for this PocketPT account first.")
    preview = create_preview(
        store_instance=store,
        route_prefix=PREFIX,
        secret=token_urlsafe(48),
        enabled=enabled is True,
        acceptance_allowed=enabled is True and acceptance is True,
        owner_ids=(owner_id,),
        native=True,
        generation_options={"enabled": enabled is True and generation is True},
    )
    engine = preview.extensions.get("alpha_generation")
    if engine is not None:
        # A process restart is a hard stop, never an implicit provider retry.
        from .generation import recover_interrupted
        recover_interrupted(store)
    for rule in preview.url_map.iter_rules():
        if rule.rule in (PREFIX + "/health", PREFIX + "/mobile/login", PREFIX + "/mobile/me", PREFIX + "/mobile/logout", PREFIX + "/login", PREFIX + "/logout") or "/operator/" in rule.rule:
            continue
        methods = set(rule.methods or ()) - {"HEAD", "OPTIONS"}
        original = preview.view_functions[rule.endpoint]

        @wraps(original)
        def view(*args, __original=original, **kwargs):
            try:
                response = __original(*args, **kwargs)
            except Exception as error:
                response = preview.handle_user_exception(error)
            response = preview.make_response(response)
            response.headers["Cache-Control"] = "private, no-store"
            response.headers["X-Content-Type-Options"] = "nosniff"
            return response

        app.add_url_rule(rule.rule, "integrated_hypertrophy_" + rule.endpoint, view, methods=methods)
    app.extensions["pocketpt_experimental_hypertrophy"] = preview.extensions
    app.config["EXPERIMENTAL_HYPERTROPHY_ENABLED"] = enabled is True
    app.config["EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID"] = owner_id
    return True


def allowlisted_account_id():
    """Return only a validated configured account id; never resolve by username."""
    raw = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID", "")
    try:
        value = int(raw)
        return value if value > 0 else None
    except (TypeError, ValueError):
        return None


def active_plan_id(user_id, selected_date, connection):
    """Resolve the Stage 8.4 accepted plan for integrated app read routes.

    A rollback changes alpha_state.active_candidate, so every app view follows
    the same authoritative route without changing historical plan rows.
    """
    if user_id != allowlisted_account_id():
        return None
    try:
        row = connection.execute(
            """SELECT COALESCE(
                    (SELECT p.id FROM alpha_candidates c JOIN training_plans p ON p.id=c.plan_id AND p.user_id=c.owner_id
                     WHERE c.id=s.active_candidate AND c.owner_id=s.owner_id AND c.status='accepted' AND p.effective_from<=?),
                    (SELECT p.id FROM training_plans p WHERE p.id=s.legacy_fallback_plan_id AND p.user_id=s.owner_id
                     AND (p.effective_from IS NULL OR p.effective_from<=?))) AS id
               FROM alpha_state s WHERE s.owner_id=? LIMIT 1""",
            (selected_date, selected_date, user_id),
        ).fetchone()
        return row[0] if row and row[0] is not None else None
    except Exception as error:
        # Pre-migration databases continue through their original read path.
        if "no such table" in str(error).lower():
            return None
        raise


def install(app):
    raw_id = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID", "")
    if not raw_id:
        return False
    try:
        owner_id = int(raw_id)
        if owner_id < 1:
            raise ValueError
        enabled = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED") == "1"
        acceptance = enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED") == "1"
        generation = enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED") == "1"
        return mount(app, SharedDatabaseStore(owner_id), owner_id,
                     enabled=enabled, acceptance=acceptance, generation=generation)
    except (ValueError, TypeError, OSError):
        logging.getLogger(__name__).warning(
            "Experimental hypertrophy routes remain unavailable because explicit account schema or configuration is missing."
        )
        return False
