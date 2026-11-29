# systemd integration

This directory contains the systemd unit that starts the
**blockchain-pattern-mcp** Docker Compose stack on boot.

## File layout

This directory ships **two compose files** with different purposes:

| File | Purpose |
|---|---|
| `docker/docker-compose.yml` (repo root) | **Development**. Has `build:` sections, uses `${HOME}` for the config volume, designed for `make docker-up-gpu` / `make docker-up-cpu` / `make docker-down`. |
| `systemd/docker-compose.yml` (this dir) | **Production / systemd**. No `build:` (images must be pre-built), uses absolute paths, designed for `systemctl enable`. |
| `systemd/docker-compose.cpu.yml` (this dir) | CPU lane overlay: `EMBEDDER_BATCH_SIZE=4` for the CPU TEI pair; enabled via `COMPOSE_FILE` in `.env` (see "CPU lane"). |

Both describe the **MCP server** but differ in TEI handling: the systemd
stack reaches TEI via the shared `pattern-tei-shared` external network (sidecars
owned by `pattern-tei-infra`), while the dev stack runs its own TEI sidecars
with unique container names. Don't edit one expecting the other to pick up
the change.

## Prerequisites

- systemd-based Linux host (Arch, Debian, Ubuntu, Fedora, …).
- Docker Engine with the Compose plugin (`docker compose version`).
- `graemer` is in the `docker` group.
- Network access at boot.
- **Both images pre-built locally** (see Step 0 below).
- **Shared TEI infra stack installed and enabled** — see
  [`pattern-tei-infra/README.md`](https://github.com/olk/pattern-tei-infra/README.md).
  The systemd MCP stack joins the `pattern-tei-shared` external network to reach
  the embedder/reranker; `pattern-tei-infra.service` must be active first.

## Step 0 — Pre-flight: build or pull the images

The systemd service runs `docker compose up -d` against **pre-built images**.
The unit has `ExecStartPre` checks that fail loudly if the MCP image is missing,
so you must either build or pull it first. TEI images are managed by the
`pattern-tei-infra` stack — build them from either repo:

**Option A — Build from source** *(requires ~20 GB disk, ~15 GB download on first run)*:
```bash
# From the repo root:
make docker-build-all
# Produces: blockchain-pattern-mcp:latest,
#           blockchain-pattern-tei-embed-gpu:latest, blockchain-pattern-tei-rerank-gpu:latest,
#           blockchain-pattern-tei-embed-cpu:latest, blockchain-pattern-tei-rerank-cpu:latest
# The TEI pairs are not started here (TEI runs in pattern-tei-infra); they are
# only needed to supply the infra stack (INSTALL.md B0 retags the -gpu pair).
```

**Option B — Pull published images** *(skip the 5 GB local build; retag to :local so the
`ExecStartPre` guard still passes)*:
```bash
VERSION=$(grep -m 1 '^version' pyproject.toml | sed -E 's/.*"([^"]+)".*/\1/')
for image in olkowa/blockchain-pattern-mcp \
            olkowa/blockchain-pattern-tei-embed-gpu \
            olkowa/blockchain-pattern-tei-rerank-gpu; do
    docker pull "${image}:${VERSION}"
    docker tag "${image}:${VERSION}" "${image##*/}:local"
done
```

If you re-pull the repo later, rerun the same pull+tag commands to refresh images.

## Step 1 — Coexist with the dev compose

The systemd-managed project is given a distinct name (`bcmcp-systemd`, set via
`COMPOSE_PROJECT_NAME` in the `.env` file). The dev compose uses unique TEI
container names (`pattern-tei-embed-dev`, `pattern-tei-rerank-dev`) and a
different host port (8823 vs 8813). Both stacks can now run **concurrently** —
no need to stop one before starting the other:

```bash
make docker-up-gpu                             # dev on :8823 (docker-up-cpu on GPU-less hosts)
sudo systemctl start blockchain-pattern-mcp      # prod on :8813
```

## Step 2 — Install

```bash
# 0. Install + enable shared TEI infra (once — see ${HOME}/pattern-tei-infra/)
sudo install -m 644 ${HOME}/pattern-tei-infra/pattern-tei-infra.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now pattern-tei-infra.service

# 1. Create the deployment directory tree.
sudo install -d /etc/blockchain-pattern-mcp/config

# 2. Copy the production compose file.
sudo install -m 644 systemd/docker-compose.yml /etc/blockchain-pattern-mcp/

# 3. Copy the application config from your existing user config.
sudo install -m 644 ~/.config/blockchain-pattern-mcp/config.json \
                /etc/blockchain-pattern-mcp/config/

# 4. Create the secret + project-name file (root:docker 640) and edit it.
#     640 root:docker — not 600 root:root — so the systemd service
#     running as User=graemer (a member of the `docker` group) can read this
#     file when docker compose auto-loads it.  The `docker` group is
#     effectively privileged; this is the standard trade-off for non-root
#     systemd services that manage Docker containers.
sudo install -o root -g docker -m 640 /dev/null /etc/blockchain-pattern-mcp/.env
sudo $EDITOR /etc/blockchain-pattern-mcp/.env
# File contents:
#   OPENCODE_API_KEY=sk-...
#   COMPOSE_PROJECT_NAME=bcmcp-systemd
#   MCP_HOST_PORT=8813          # change to avoid port conflicts with other MCP servers

# 5. Install the unit file.
sudo install -m 644 systemd/blockchain-pattern-mcp.service \
                /etc/systemd/system/

# 6. Reload systemd, enable, and start.
sudo systemctl daemon-reload
sudo systemctl enable --now blockchain-pattern-mcp.service
```

The `.env` file lives **inside** `/etc/blockchain-pattern-mcp/` alongside the
compose file, keeping the entire deployment self-contained.

### Generator LLM configuration

The generator LLM inside the container is accessed via the **LlamaIndex
LiteLLM** integration and follows **LiteLLM's model syntax**:
`<provider>/<model>` (e.g. `openai/gpt-4o-mini`). It is configured through
`config/config.json` (step 3 above) or the `GENERATOR_PROVIDER`,
`GENERATOR_MODEL`, `GENERATOR_BASE_URL`, and `GENERATOR_API_KEY` settings —
the API key in the `.env` file (step 4) must match the provider you configure.
For the full list of providers and model names see the
[LiteLLM Providers documentation](https://docs.litellm.ai/docs/providers) and
the main README's
[Generator LLM section](../README.md#generator-llm-llamaindex-litellm).

## Step 3 — Verify

`systemctl status` reports `active (exited)` within seconds of boot, but the
MCP container takes **up to ~2 minutes** to become healthy (embeds 24 slug
nodes through TEI; `start_period: 120s`);
TEI readiness is owned by `pattern-tei-infra` (`start_period: 120s` there).
The unit does **not** wait for healthchecks.

```bash
systemctl status blockchain-pattern-mcp                          # service state
journalctl -u blockchain-pattern-mcp -n 50                       # last 50 log lines
docker compose -p bcmcp-systemd -f /etc/blockchain-pattern-mcp/docker-compose.yml ps
docker inspect -f '{{.State.Health.Status}}' blockchain-pattern-mcp   # "healthy" once warmed up
```

The image healthcheck is a TCP connect probe on container port 8050 — the
server binds only after lifespan warmup, so connect = fully ready.
`GET /health` on the HTTP port returns **404 by design** (FastMCP
streamable-http exposes no GET /health); probe liveness with the healthcheck
above or a JSON-RPC `initialize` POST to `/mcp`.

## CPU lane

When the `pattern-tei-infra` host has no NVIDIA GPU, run the CPU TEI pair there and this overlay here. Infra side (once):

```bash
make docker-build-tei-cpu   # if the -cpu images are not local yet
docker tag blockchain-pattern-tei-embed-cpu:latest pattern-tei-embed:latest
docker tag blockchain-pattern-tei-rerank-cpu:latest pattern-tei-rerank:latest
sudo systemctl restart pattern-tei-infra
```

This side:

```bash
sudo install -m 644 systemd/docker-compose.cpu.yml /etc/blockchain-pattern-mcp/
# append to /etc/blockchain-pattern-mcp/.env:
#   COMPOSE_FILE=docker-compose.yml:docker-compose.cpu.yml
sudo systemctl reload blockchain-pattern-mcp
```

The `-cpu` pair serves the same model repos as the GPU pair, so the
embedding-index snapshot is shared — switching lanes never forces a re-embed.
Switch back by removing the `COMPOSE_FILE` line, retagging the `-gpu` images,
and reloading both units.

## Day-to-day commands

```bash
sudo systemctl start blockchain-pattern-mcp        # start
sudo systemctl stop blockchain-pattern-mcp         # stop (compose down)
sudo systemctl restart blockchain-pattern-mcp      # stop + start
sudo systemctl reload blockchain-pattern-mcp       # recreate containers to pick up
                                                   # compose / env file edits
journalctl -u blockchain-pattern-mcp -n 200        # recent logs
docker compose -p bcmcp-systemd -f /etc/blockchain-pattern-mcp/docker-compose.yml logs -f
```

`restart` stops the stack (SIGTERM, 10 s grace, then SIGKILL via `compose down`)
and brings it back up. `reload` is lighter: it recreates changed containers in
place and is the right tool after editing the compose file or the `.env` file.

## Updating the stack (new code → new containers)

```bash
# 1. Rebuild images in the repo.
make docker-build-all

# 2. Recreate containers without full stop/start.
sudo systemctl reload blockchain-pattern-mcp
```

## Restart policy

Container restart policies live in `systemd/docker-compose.yml`
(`on-failure` for the MCP server). TEI restart policies live in the
`pattern-tei-infra` stack. The systemd unit deliberately does **not** set
`Restart=`, so we don't double-manage the stack: containers own their
in-run restarts, the unit only manages the stack's presence at boot.

## Uninstall

```bash
sudo systemctl disable --now blockchain-pattern-mcp.service
sudo rm /etc/systemd/system/blockchain-pattern-mcp.service
sudo systemctl daemon-reload
sudo rm -rf /etc/blockchain-pattern-mcp
```

## Troubleshooting

- **`start request repeated too quickly`** / **`docker image inspect` failed** →
  images aren't built locally. Run `make docker-build-all` from the repo.
- **`Failed to load environment file`** → `/etc/blockchain-pattern-mcp/.env`
  is missing or unreadable. Recreate with `sudo install -m 600 …`.
- **`active (exited)` but `docker compose ps` shows `Exit`/`Restarting`** → a
  container is crash-looping. Check `docker compose -p bcmcp-systemd logs <svc>`.
- **`active (exited)` but no containers** → `docker compose up -d` failed;
  check `journalctl -u blockchain-pattern-mcp`.
- **MCP server can't reach TEI at boot** → wait ~2 min for TEI's
  `start_period` to elapse, or check TEI health with `docker compose ps`.
- **`network pattern-tei-shared not found`** → the shared TEI infra stack isn't
  running. Start it first: `sudo systemctl start pattern-tei-infra`.

## Files

- `blockchain-pattern-mcp.service` — the systemd unit.
- `docker-compose.yml` — production Compose (installed to `/etc/blockchain-pattern-mcp/`).
- `docker-compose.cpu.yml` — CPU lane overlay (installed alongside it when the TEI infra host has no GPU).
- `README.md` — this file.
