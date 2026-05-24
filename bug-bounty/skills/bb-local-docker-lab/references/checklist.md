# Local Docker Lab Checklist

- Check for `compose.yaml`, `docker-compose.yml`, `Dockerfile`, `.devcontainer/`, `.env.example`, `Makefile`, and package scripts.
- Run configuration validation before starting services.
- Bind exposed ports to `127.0.0.1`.
- Use test credentials and disposable storage.
- Disable outbound email, SMS, payment, webhook, and analytics integrations when possible.
- Capture startup errors and dependency requirements.
- Record the exact commit, branch, command, and local URL used for reproduction.
- Note whether Docker, Heroku, Gitpod, Windows, or safety-mode checks disable vulnerable branches.
- For unsafe local variants, use a second localhost port, a disposable container, and clear report labeling.
- For file-write PoCs, save and restore the original file or use a disposable filesystem.
