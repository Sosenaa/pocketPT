"""Allow bounded AI generation and starter-meal preparation to finish."""
# Coaching generation, critique and bounded correction share a 110-second budget.
# Mobile setup also prepares meals and allows 150 seconds.
# Gunicorn's 30-second default would otherwise kill a valid setup request.
timeout = 180
