"""Run the Flask suites against disposable SQLite files without network access."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestLoader, TextTestRunner
from unittest.mock import patch
from contextlib import ExitStack
import os
import secrets
import socket
import sys

root = Path(__file__).resolve().parents[1]
backend = root / 'backend'
sys.path[:0] = [str(backend), str(root)]

with ExitStack() as policies:
    isolated = policies.enter_context(TemporaryDirectory(prefix='pocketpt-tests-'))
    policies.callback(os.chdir, root)
    os.chdir(isolated)
    if Path.cwd().resolve() != Path(isolated).resolve() or Path('users.db').exists():
        raise RuntimeError('A fresh disposable working directory is required.')
    for key in ('OPENAI_API_KEY','USDA_API_KEY','POCKETPT_DB_PATH','DATABASE_URL','RENDER','RENDER_SERVICE_ID'):
        os.environ.pop(key,None)
    for key in tuple(os.environ):
        if key.startswith('POCKETPT_TRAINING_'):
            os.environ.pop(key, None)
    os.environ.update(PYTHON_DOTENV_DISABLED='1', FLASK_SECRET_KEY=secrets.token_hex(32),
                      POCKETPT_HYPERTROPHY_SHARED_APPROVAL='0', POCKETPT_HYPERTROPHY_TEST_BUDGET_NANO='0')
    # Prevent old python-dotenv versions from loading the repository environment.
    policies.enter_context(patch('dotenv.load_dotenv',return_value=False))
    for target in ('socket.socket.connect','socket.socket.connect_ex','socket.getaddrinfo'):
        policies.enter_context(patch(target,side_effect=RuntimeError('Network disabled for PocketPT tests')))
    # Import application modules before any historical suite patches a database
    # connector, so a module cannot retain another test's temporary connector.
    import app
    loader=TestLoader()
    suite=loader.loadTestsFromNames(sys.argv[1:]) if len(sys.argv)>1 else loader.discover(str(backend),pattern='test_*.py')
    try:
        result=TextTestRunner(verbosity=1).run(suite)
    finally:
        os.chdir(root)
raise SystemExit(not (result.wasSuccessful() and result.testsRun))
