"""Allow bounded AI generation and starter-meal preparation to finish."""
# AI requests stop after 45 seconds; the mobile setup request allows 110.
# Gunicorn's 30-second default would otherwise kill a valid setup request.
timeout = 120
