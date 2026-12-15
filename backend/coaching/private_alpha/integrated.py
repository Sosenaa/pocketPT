"""Mount the reviewed hypertrophy lifecycle inside PocketPT's existing API.

This adapter reuses the normal mobile bearer authentication and the normal
users.db. The separate loopback preview factory remains available to synthetic
tests until alpha records have been safely archived and the old preview retired.
"""
from contextlib import closing
from functools import wraps
import logging
import os
import sqlite3
import json
from secrets import token_urlsafe

from flask import current_app, jsonify, request, session

from .shared_store import SharedDatabaseStore
from .http import create_preview

PREFIX = "/api/coaching/hypertrophy"


def coaching_body(body):
    """Project normal PocketPT facility choices into the existing Stage 8.4 contract."""
    result = {k:body.get(k) for k in ('age','weight','height','gender','goal','trainingEnvironment','activity')}
    result['trainingEnvironment'] = {
        'basic_gym':'limited_gym', 'home_gym':'home', 'home_bodyweight':'home',
        'mixed':'limited_gym',
    }.get(result['trainingEnvironment'], result['trainingEnvironment'])
    return result


def access_snapshot(user_id):
    """Return an explicit account gate result without exposing other accounts.

    This is also used when the experimental routes cannot be mounted. The
    mobile app must be able to distinguish an ordinary, non-allowlisted account
    from an allowlisted account whose feature or additive schema is unavailable.
    """
    from . import cohort
    owner_id = allowlisted_account_id()
    try:
        with closing(SharedDatabaseStore(user_id).connect()) as con:
            if not con.execute("SELECT 1 FROM users WHERE id=?", (user_id,)).fetchone():
                return {"allowed": False, "enabled": False, "code": "account_not_found",
                        "hypertrophy_required": False}
            intent = athlete_intent(con, user_id)
            if cohort.enabled():
                exists = con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='hypertrophy_test_members'").fetchone()
                if not exists:
                    return {"allowed": False, "enabled": False, "code": "schema_missing", **intent}
                if not cohort.member(con, user_id):
                    return {"allowed": False, "enabled": False, "code": "testing_code_required", **intent}
                owner_id = user_id
            if owner_id is None:
                return {"allowed": False, "enabled": False, "code": "account_configuration_missing",
                        **intent}
            if user_id != owner_id:
                return {"allowed": False, "enabled": False, "code": "not_allowlisted", **intent}
            tables = {row[0] for row in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )}
            required = {
                "alpha_state", "alpha_assessments", "alpha_screens", "alpha_candidates",
                "alpha_human_reviews", "alpha_events", "alpha_generation_jobs",
                "alpha_generation_approvals", "alpha_generation_requests",
                "coaching_review_reports", "coaching_decision_keys", "coaching_block_revisions",
            }
            if not required.issubset(tables):
                return {"allowed": True, "enabled": False, "code": "schema_missing", **intent}
            state = con.execute("SELECT paused FROM alpha_state WHERE owner_id=?", (owner_id,)).fetchone()
            if not state:
                return {"allowed": True, "enabled": False, "code": "schema_missing", **intent}
            paused = bool(state[0])
    except (OSError, ValueError, sqlite3.Error):
        return {"allowed": owner_id is not None and user_id == owner_id,
                "enabled": False, "code": "backend_unavailable", "hypertrophy_required": None}

    enabled = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED") == "1" and not paused
    if paused:
        code = "paused"
    elif not enabled:
        code = "temporarily_disabled"
    else:
        code = None
    return {
        "allowed": True,
        "enabled": enabled,
        "code": code,
        **intent,
        "generation_enabled": enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED") == "1" and (not cohort.enabled() or cohort.budget() > 0),
        "acceptance_allowed": enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED") == "1",
    }


def athlete_intent(connection, user_id):
    """Classify only the authenticated athlete's saved training intent.

    This prevents an unavailable experimental route from silently sending a
    hypertrophy athlete to the older generator. Missing optional profile data
    falls back to the saved setup goal; it never fabricates training history.
    """
    detail = connection.execute(
        "SELECT goal FROM user_details WHERE user_id=? ORDER BY id DESC LIMIT 1", (user_id,)
    ).fetchone()
    profile = connection.execute(
        "SELECT profile_json FROM coaching_profiles WHERE user_id=?", (user_id,)
    ).fetchone()
    profile_goal = None
    if profile:
        try:
            value = json.loads(profile["profile_json"])
            profile_goal = value.get("primary_goal") if isinstance(value, dict) else None
        except (TypeError, ValueError):
            # An invalid profile cannot erase a known gain-muscle setup goal.
            profile_goal = None
    hypertrophy = (bool(detail and detail["goal"] == "gain_muscle") or profile_goal == "hypertrophy")
    return {"hypertrophy_required": hypertrophy}


def register_access_endpoint(app):
    """Always mount a safe access check, including while coaching is unconfigured."""
    endpoint = "pocketpt_hypertrophy_access"
    if endpoint in app.view_functions:
        return

    def access():
        from mobile_auth import mobile_identity

        authorization = request.headers.get("Authorization")
        if authorization:
            identity = mobile_identity(authorization)
            if identity is None:
                return jsonify({"error": "Your mobile session expired. Log in again.", "code": "session_expired"}), 401
            user_id = identity["id"]
        else:
            user_id = session.get("id")
            if user_id is None:
                return jsonify({"error": "Unauthorized", "code": "unauthorized"}), 401
        result = access_snapshot(user_id)
        status = 503 if result["code"] == "backend_unavailable" else 200
        return jsonify(result), status

    app.add_url_rule(PREFIX + "/access", endpoint, access, methods=["GET"])

    @app.post(PREFIX + '/join')
    def join_cohort():
        from mobile_auth import mobile_identity
        from . import cohort
        authorization = request.headers.get('Authorization')
        identity = mobile_identity(authorization) if authorization else None
        user_id = identity['id'] if identity else (session.get('id') if not authorization else None)
        if type(user_id) is not int:
            return jsonify(error='Sign in to continue.', code='unauthorized'), 401
        data = request.get_json(silent=True)
        try:
            cohort.join(user_id, data.get('code') if isinstance(data, dict) else None)
        except (ValueError, sqlite3.Error) as error:
            return jsonify(error=str(error) if isinstance(error, ValueError) else 'Testing access is unavailable.', code='testing_access_denied'), 403
        sync = current_app.extensions.get('sync_stage84_assessment')
        if sync:
            try:
                sync(user_id)
            except (ValueError, sqlite3.Error):
                # An incomplete profile can be completed in the assessment screen.
                logging.getLogger(__name__).warning('Coaching assessment needs completion in Train.')
        return jsonify(access_snapshot(user_id))


def mount(app, store, owner_id, *, enabled=False, acceptance=False, generation=False):
    register_access_endpoint(app)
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
        if rule.rule in (PREFIX + "/health", PREFIX + "/access", PREFIX + "/mobile/login", PREFIX + "/mobile/me", PREFIX + "/mobile/logout", PREFIX + "/login", PREFIX + "/logout") or "/operator/" in rule.rule:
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
    if not account_enabled(user_id, connection):
        return None
    try:
        row = connection.execute(
            """SELECT (SELECT p.id FROM alpha_candidates c JOIN training_plans p ON p.id=c.plan_id AND p.user_id=c.owner_id
                     WHERE c.id=s.active_candidate AND c.owner_id=s.owner_id AND c.status='accepted' AND p.effective_from<=?) AS id
               FROM alpha_state s WHERE s.owner_id=? LIMIT 1""",
            (selected_date, user_id),
        ).fetchone()
        return row[0] if row and row[0] is not None else None
    except Exception as error:
        # Pre-migration databases continue through their original read path.
        if "no such table" in str(error).lower():
            return None
        raise


def install(app):
    register_access_endpoint(app)
    from . import cohort
    if cohort.enabled():
        return mount_cohort(app)
    raw_id = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCOUNT_ID", "")
    if not raw_id:
        return False


def account_enabled(user_id, con=None):
    from . import cohort
    if not cohort.enabled():
        return user_id is not None and user_id == allowlisted_account_id()
    if con is None:
        with closing(SharedDatabaseStore(user_id).connect()) as connection:
            return account_enabled(user_id, connection)
    try:
        return cohort.member(con, user_id)
    except sqlite3.Error:
        return False


def mount_cohort(app):
    """Bind the existing lifecycle to the authenticated account on each request.

    Each generation worker retains its own fixed account store after dispatch.
    The template supplies the existing route contracts without holding user data.
    """
    from . import cohort
    enabled = os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED') == '1'
    acceptance = enabled and os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED') == '1'
    generation = enabled and os.environ.get('POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED') == '1' and cohort.budget() > 0
    def preview_for(user_id):
        return create_preview(store_instance=SharedDatabaseStore(user_id), route_prefix=PREFIX,
            secret=token_urlsafe(48), enabled=enabled, acceptance_allowed=acceptance, native=True,
            generation_options={'enabled': generation, 'cohort_budget': True})
    try:
        template = preview_for(1)
        if generation:
            from .generation import recover_interrupted
            recover_interrupted(SharedDatabaseStore(1))
    except (ValueError, OSError, sqlite3.Error):
        logging.getLogger(__name__).warning('Hypertrophy cohort schema is unavailable; install it before enabling the cohort.')
        return False
    for rule in template.url_map.iter_rules():
        if not rule.rule.startswith(PREFIX + '/') or rule.rule in (
            PREFIX + '/health', PREFIX + '/access', PREFIX + '/mobile/login', PREFIX + '/mobile/me',
            PREFIX + '/mobile/logout', PREFIX + '/login', PREFIX + '/logout') or '/operator/' in rule.rule:
            continue
        endpoint = rule.endpoint
        methods = set(rule.methods or ()) - {'HEAD', 'OPTIONS'}
        def view(*args, __endpoint=endpoint, **kwargs):
            from mobile_auth import mobile_identity
            authorization = request.headers.get('Authorization')
            identity = mobile_identity(authorization) if authorization else None
            user_id = identity['id'] if identity else (session.get('id') if not authorization else None)
            if type(user_id) is not int:
                return jsonify(error='Sign in to continue.', code='unauthorized'), 401
            if not account_enabled(user_id):
                return jsonify(error='Enter your shared testing access code in Train.', code='testing_code_required'), 403
            preview = preview_for(user_id)
            try:
                response = preview.view_functions[__endpoint](*args, **kwargs)
            except Exception as error:
                response = preview.handle_user_exception(error)
            response = preview.make_response(response)
            response.headers['Cache-Control'] = 'private, no-store'
            response.headers['X-Content-Type-Options'] = 'nosniff'
            return response
        app.add_url_rule(rule.rule, 'cohort_hypertrophy_' + endpoint, view, methods=methods)
    app.config['EXPERIMENTAL_HYPERTROPHY_ENABLED'] = enabled
    return True
    try:
        owner_id = int(raw_id)
        if owner_id < 1:
            raise ValueError
        enabled = os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ENABLED") == "1"
        acceptance = enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_ACCEPTANCE_ENABLED") == "1"
        generation = enabled and os.environ.get("POCKETPT_EXPERIMENTAL_HYPERTROPHY_GENERATION_ENABLED") == "1"
        return mount(app, SharedDatabaseStore(owner_id), owner_id,
                     enabled=enabled, acceptance=acceptance, generation=generation)
    except (ValueError, TypeError, OSError, sqlite3.Error):
        logging.getLogger(__name__).warning(
            "Experimental hypertrophy routes remain unavailable because explicit account schema or configuration is missing."
        )
        return False
