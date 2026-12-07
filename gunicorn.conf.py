"""Allow bounded AI generation and starter-meal preparation to finish."""
# Coaching generation, critique and bounded correction share a 110-second budget.
# Mobile setup also prepares meals and allows 150 seconds.
# Gunicorn's 30-second default would otherwise kill a valid setup request.
timeout = 180
# Serve authenticated progress polls while another request waits for the model.
# Keep a single process/default resource allocation; no extra paid worker required.
worker_class = 'gthread'
threads = 4
