"""Optional namespace on the existing host; two independent WSGI applications."""
import os,logging
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.wrappers import Response

PREFIX='/private-alpha'

def compose(legacy,alpha=None):
    # Always reserve the namespace: an off switch cannot fall through to a
    # production catch-all route or accidentally authenticate against its DB.
    disabled=Response('Private alpha is unavailable.',status=503,mimetype='text/plain')
    return DispatcherMiddleware(legacy,{PREFIX:alpha if alpha is not None else disabled})

def create_app():
    # Existing startup/schema behaviour remains owned by the legacy application.
    from backend.app import app as legacy
    alpha=None
    if os.environ.get('POCKETPT_PRIVATE_ALPHA_MOUNT')=='1':
        try:
            from .wsgi import create_app as alpha_factory
            alpha=alpha_factory()
        except Exception as error:
            # Preview misconfiguration must not prevent the existing app starting.
            # Never log credentials or private assessment/error-message content.
            logging.getLogger(__name__).error('Private alpha unavailable (%s); ordinary routes retained.',type(error).__name__)
    return compose(legacy,alpha)
