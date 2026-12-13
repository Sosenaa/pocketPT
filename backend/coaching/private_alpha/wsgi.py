"""Dedicated Linux preview entry point. Never imports the production application."""
from pathlib import Path
import os
from .http import create_preview

def create_app():
    root=Path(os.environ['POCKETPT_ALPHA_ROOT'])
    if not (root/'owner'/'alpha.sqlite3').exists() and not os.environ.get('POCKETPT_ALPHA_STORE'):
        raise ValueError('Explicitly provision the isolated persistent store first.')
    return create_preview(os.environ['POCKETPT_ALPHA_STORE'],root=root,secret=os.environ['POCKETPT_ALPHA_SECRET'],
        native=True,require_https=True,enabled=os.environ.get('POCKETPT_PRIVATE_ALPHA_ENABLED')=='1',
        acceptance_allowed=os.environ.get('POCKETPT_ALPHA_ACCEPTANCE_ENABLED')=='1',
        generation_options={'enabled':os.environ.get('POCKETPT_ALPHA_GENERATION_ENABLED')=='1'},
        operator_secret=os.environ['POCKETPT_ALPHA_OPERATOR_SECRET'])
