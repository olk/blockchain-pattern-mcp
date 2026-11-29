# INSTALL — deployment runbook for AI agents

Step-by-step instructions for an AI agent (Claude Code, Codex, OpenCode, …)
to install **blockchain-pattern-mcp** on the Linux host the agent runs on.
All steps are non-interactive: files are written with heredocs, every step has
a verification command with its expected output. Run commands from the repo
root unless noted. Requires a clone of this repo (this file lives in it).

Human-oriented background: [README.md](README.md) (configuration reference,
MCP client setup) and [systemd/README.md](systemd/README.md) (systemd
deep-dive, troubleshooting).

## What gets installed

| Component | Image (Docker Hub — public registry) | Role |
|---|---|---|
| MCP server | `olkowa/blockchain-pattern-mcp` | Tool server, streamable-http on container port 8050 |
| TEI embedder | `olkowa/blockchain-pattern-tei-embed-gpu` | Qwen3-Embedding-0.6B sidecar (CUDA, sm ≥ 61); required for retrieval |
| TEI reranker | `olkowa/blockchain-pattern-tei-rerank-gpu` | Reranker sidecar (CUDA, sm ≥ 61); required for retrieval |

Tags: `latest` plus a pinned release tag per image — the same version tag for
all three (`make docker-publish-tei` pushes the `-gpu` TEI pair with the MCP
version). GHCR mirrors of these images are not anonymously pullable — use
Docker Hub. Images are **linux/amd64 only**; on arm64 hosts build locally
instead: `make docker-build-all`.

Pick exactly ONE path:

| | Path A — Compose stack | Path B — systemd stack |
|---|---|---|
| Use when | evaluating / developing; no sudo available | persistent host service, starts at boot |
| Needs root | no (Docker group membership only) | yes (`sudo`) |
| Host port | 8823 | 8813 |
| TEI sidecars | own copies inside the compose project | shared `pattern-tei-infra` stack |
| Survives reboot | no (manual `up -d`) | yes (systemd unit) |

Both paths can run concurrently (distinct container names and ports).

## 0. Preconditions (both paths)

```bash
test -f docker/docker-compose.yml && echo "repo clone: OK"
docker compose version                      # needs ≥ v2.20
id -nG | tr ' ' '\n' | grep -qx docker && echo "docker group: OK"
nvidia-smi -L                                    # an NVIDIA GPU is required (TEI sidecars reserve it via CDI; CPU-only hosts use the -cpu pair, note after A6)
df -h /var/lib/docker                       # ≥ 18 GB free (MCP ≈ 1 GB, TEI ≈ 14 GB)
```

For Path B additionally:

```bash
systemctl is-system-running                 # expect "running" or "degraded"
```

The deployed stack defaults to **Muse Spark 1.3 Contributor** (via the OpenCode
Go gateway) as generator LLM, so obtain an `OPENCODE_API_KEY`. To use another
provider (MiniMax, OpenAI, DeepSeek, Ollama, …) see
[Switching the generator LLM](#switching-the-generator-llm) — the install steps
below stay the same.

## Path A — Compose stack (repo clone, no build, no root)

`docker/docker-compose.yml` has no `build:` sections; images are parameterized
(`${MCP_IMAGE}`, `${TEI_IMAGE}`, `${TEI_RERANK_IMAGE}`, `${OPENCODE_API_KEY}`,
`${MCP_HOST_PORT}`) and resolved from an env file.

```bash
# A1. Resolve the MCP release version and pull the images. The TEI images
#     carry the same version tag as the MCP server.
VERSION=$(grep -m 1 '^version' pyproject.toml | sed -E 's/.*"([^"]+)".*/\1/')
docker pull "olkowa/blockchain-pattern-mcp:${VERSION}"
# If a pull 404s (no published release yet — confirm at
# https://hub.docker.com/r/olkowa/blockchain-pattern-mcp/tags), build locally
# instead:
#   make docker-build-all
# and in step A2 use the local build tags: MCP_IMAGE=blockchain-pattern-mcp:latest,
# TEI_IMAGE=blockchain-pattern-tei-embed-gpu:latest,
# TEI_RERANK_IMAGE=blockchain-pattern-tei-rerank-gpu:latest.
docker pull "olkowa/blockchain-pattern-tei-embed-gpu:${VERSION}"
docker pull "olkowa/blockchain-pattern-tei-rerank-gpu:${VERSION}"
# If a pull fails (tag not published), list available tags and use latest:
#   curl -fsS 'https://hub.docker.com/v2/repositories/olkowa/blockchain-pattern-mcp/tags'

# A2. Write the env file next to the compose file (compose interpolation source).
cat > docker/.env <<EOF
MCP_IMAGE=olkowa/blockchain-pattern-mcp:${VERSION}
TEI_IMAGE=olkowa/blockchain-pattern-tei-embed-gpu:${VERSION}
TEI_RERANK_IMAGE=olkowa/blockchain-pattern-tei-rerank-gpu:${VERSION}
OPENCODE_API_KEY=sk-REPLACE-ME
MCP_HOST_PORT=8823
EOF

# A3. Sanity check: interpolation resolved to the Hub refs (each printed image:
#     olkowa/blockchain-pattern-mcp:…, olkowa/blockchain-pattern-tei-embed-gpu:…,
#     olkowa/blockchain-pattern-tei-rerank-gpu:…). Empty OPENCODE_API_KEY warning
#     is expected only if you skipped the key.
docker compose --env-file docker/.env -f docker/docker-compose.yml config | grep 'image:'

# A4. Start. TEI sidecars cold-start model weights; first start takes ~2 min.
docker compose --env-file docker/.env -f docker/docker-compose.yml up -d

# A5. Wait until all three report "healthy" (poll if still "starting").
docker inspect -f '{{.Name}} {{.State.Health.Status}}' \
  blockchain-pattern-tei-embed-dev blockchain-pattern-tei-rerank-dev blockchain-pattern-mcp-dev

# A6. Probe the MCP endpoint — must print 200.
#     (GET /health is 404 by design; the JSON-RPC initialize POST is the probe.)
curl -s -o /dev/null -w '%{http_code}\n' -X POST "http://localhost:8823/mcp" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"0.0.0"}},"id":1}'
```

CPU-only hosts: build the `-cpu` pair (`make docker-build-tei-cpu`) and append
`-f docker/docker-compose.cpu.yml` to the A3/A4/`down` commands above (or run
`make docker-up-cpu` from a repo checkout) — same models, shared
embedding-index snapshot. The first start re-embeds the 24 domain-slug nodes
once (the ONNX→safetensors switch invalidates any old snapshot), then restarts
are warm.

Installed endpoint: `http://localhost:8823/mcp` (streamable-http).

Stop / remove the stack:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml down
rm docker/.env   # contains the API key — remove or keep as you prefer
```

Config in Path A is the repo file `config/config.json` (mounted at
`/app/config`); after editing it, restart the server container to apply.

## Path B — systemd stack (persistent, sudo required)

Layout on the host:

| Path | Content |
|---|---|
| `/etc/pattern-tei-infra/` | TEI compose (from the `pattern-tei-infra` repo) |
| `/etc/systemd/system/pattern-tei-infra.service` | TEI stack unit |
| `/etc/blockchain-pattern-mcp/` | MCP compose + `.env` |
| `/etc/blockchain-pattern-mcp/config/config.json` | MCP configuration |
| `/etc/systemd/system/blockchain-pattern-mcp.service` | MCP stack unit |

Run all steps as the user that will own the services (must be in the `docker`
group). Both unit templates hardcode `User=graemer` (the author's username) —
the `sed` below substitutes the invoking user.

### B0 — shared TEI infra (prerequisite, once)

```bash
VERSION=$(grep -m 1 '^version' pyproject.toml | sed -E 's/.*"([^"]+)".*/\1/')   # TEI images carry the MCP release tag
git clone https://github.com/olk/pattern-tei-infra /tmp/pattern-tei-infra

# Pull Hub images and retag to the local names the infra compose expects
# (pattern-tei-embed:latest / pattern-tei-rerank:latest).
docker pull "olkowa/blockchain-pattern-tei-embed-gpu:${VERSION}"
docker pull "olkowa/blockchain-pattern-tei-rerank-gpu:${VERSION}"
docker tag "olkowa/blockchain-pattern-tei-embed-gpu:${VERSION}" pattern-tei-embed:latest
docker tag "olkowa/blockchain-pattern-tei-rerank-gpu:${VERSION}" pattern-tei-rerank:latest

sudo install -d /etc/pattern-tei-infra
sudo install -m 644 /tmp/pattern-tei-infra/docker-compose.yml /etc/pattern-tei-infra/
sed "s/^User=graemer$/User=${USER}/" /tmp/pattern-tei-infra/pattern-tei-infra.service \
  | sudo tee /etc/systemd/system/pattern-tei-infra.service > /dev/null
sudo chmod 644 /etc/systemd/system/pattern-tei-infra.service
sudo systemctl daemon-reload
sudo systemctl enable --now pattern-tei-infra.service

# Verify: both containers must report "healthy" (cold start up to ~2 min).
docker inspect -f '{{.Name}} {{.State.Health.Status}}' pattern-tei-embed pattern-tei-rerank
```

Note: this stack is shared with the sibling `architecture-pattern-mcp`,
`agent-pattern-mcp`, and `design-pattern-mcp` servers. If any of them
has it already installed and running on the host, skip B0 entirely.

CPU-only infra host: run the `-cpu` TEI pair instead — `make docker-build-tei-cpu`,
then in B0 retag the `-cpu` images (`docker tag blockchain-pattern-tei-embed-cpu:latest
pattern-tei-embed:latest`, same for rerank) instead of pulling, and enable this
stack's CPU lane (`systemd/docker-compose.cpu.yml` via `COMPOSE_FILE` — see
`systemd/README.md` "CPU lane"). Same models, shared embedding-index snapshot.

### B1 — MCP image under the local name the unit checks

```bash
VERSION=$(grep -m 1 '^version' pyproject.toml | sed -E 's/.*"([^"]+)".*/\1/')
docker pull "olkowa/blockchain-pattern-mcp:${VERSION}"
docker tag "olkowa/blockchain-pattern-mcp:${VERSION}" blockchain-pattern-mcp:latest
```

(`blockchain-pattern-mcp.service` runs `ExecStartPre=docker image inspect
blockchain-pattern-mcp:latest` — the retag is what makes that pass.)

### B2 — configuration files under `/etc/blockchain-pattern-mcp/`

```bash
sudo install -d /etc/blockchain-pattern-mcp/config
sudo install -m 644 systemd/docker-compose.yml /etc/blockchain-pattern-mcp/
# The repo config is the canonical template ({env:VAR:-default} expansion;
# compose-provided env vars override it).
sudo install -m 644 config/config.json /etc/blockchain-pattern-mcp/config/

# .env — read by the unit (EnvironmentFile) and by compose interpolation.
# root:docker 640: the service runs as a non-root docker-group user, which
# must be able to read the file; the docker group is effectively privileged.
sudo tee /etc/blockchain-pattern-mcp/.env > /dev/null <<EOF
OPENCODE_API_KEY=sk-REPLACE-ME
COMPOSE_PROJECT_NAME=bcmcp-systemd
MCP_HOST_PORT=8813
EOF
sudo chown root:docker /etc/blockchain-pattern-mcp/.env
sudo chmod 640 /etc/blockchain-pattern-mcp/.env
```

### B3 — install and enable the unit

```bash
sed "s/^User=graemer$/User=${USER}/" systemd/blockchain-pattern-mcp.service \
  | sudo tee /etc/systemd/system/blockchain-pattern-mcp.service > /dev/null
sudo chmod 644 /etc/systemd/system/blockchain-pattern-mcp.service
sudo systemctl daemon-reload
sudo systemctl enable --now blockchain-pattern-mcp.service
```

### B4 — verify

```bash
systemctl is-active blockchain-pattern-mcp                          # "active" (Type=oneshot → active (exited) is correct)
docker inspect -f '{{.State.Health.Status}}' blockchain-pattern-mcp # "healthy" (≤ ~40 s after start)
curl -s -o /dev/null -w '%{http_code}\n' -X POST "http://localhost:8813/mcp" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"0.0.0"}},"id":1}'   # 200
docker exec blockchain-pattern-mcp python -c "import urllib.request; print(urllib.request.urlopen('http://pattern-tei-embed:8080/health').status)"  # 200 = TEI reachable
```

Installed endpoint: `http://localhost:8813/mcp` (streamable-http).

### B5 — day-2 operations

```bash
sudo systemctl stop     blockchain-pattern-mcp   # compose down
sudo systemctl start    blockchain-pattern-mcp   # compose up -d
sudo systemctl reload   blockchain-pattern-mcp   # recreate containers after editing
                                                 # /etc/blockchain-pattern-mcp/ compose or .env
# Update to a newer release: re-run B1 pull+retag, then
sudo systemctl reload blockchain-pattern-mcp
# Logs
journalctl -u blockchain-pattern-mcp -n 50
docker compose -p bcmcp-systemd -f /etc/blockchain-pattern-mcp/docker-compose.yml logs -f
```

## Switching the generator LLM

Both compose files ship the Muse Spark generator env block (OpenCode Go
gateway). To use another LiteLLM provider, edit the `GENERATOR_*` lines in the
installed compose file — Path A: `docker/docker-compose.yml`; Path B:
`/etc/blockchain-pattern-mcp/docker-compose.yml` — e.g. for MiniMax:

```yaml
      - GENERATOR_PROVIDER=minimax
      - GENERATOR_MODEL=minimax/MiniMax-M2.7      # LiteLLM syntax: provider/model
      - GENERATOR_BASE_URL=https://api.minimax.io/v1
      - GENERATOR_API_KEY=${MINIMAXAI_API_KEY}
```

(Keep the provider a litellm-known prefix: this agent rebuilds
`<provider>/<model>` itself, so an unknown prefix would not route. Drop or
empty `GENERATOR_SESSION_ID` for providers that need no session header.)

then put `MINIMAXAI_API_KEY=sk-...` in the env file (`docker/.env` resp.
`/etc/blockchain-pattern-mcp/.env`) and restart (A: `down` + `up -d`;
B: `sudo systemctl restart blockchain-pattern-mcp`). Full provider list:
[LiteLLM providers](https://docs.litellm.ai/docs/providers).

## Troubleshooting

| Symptom | Cause → fix |
|---|---|
| `GET /health` returns 404 | Expected — FastMCP streamable-http exposes no GET /health. Probe `POST /mcp` (A6/B4). |
| `/var/cache/blockchain-pattern-mcp` missing on the host although the log shows a cache hit | Expected — the logged path is the *in-container* view of the named volume. Host data lives at `docker volume inspect --format '{{.Mountpoint}}' blockchain-pattern-mcp-dev-embedding-index` (or `-systemd-`); list it without sudo via `docker exec <container> ls /var/cache/blockchain-pattern-mcp/embedding-index`. Verify the mount with `docker inspect -f '{{json .Mounts}}' <container>`. |
| `docker image inspect blockchain-pattern-mcp:latest` failed (unit start) | B1 retag step missed or used a different tag. |
| `network pattern-tei-shared not found` | TEI infra not running: `sudo systemctl start pattern-tei-infra.service`. |
| MCP container unhealthy; logs show TEI connection errors | TEI still cold-starting — recheck health after warmup (MCP `start_period: 120s`, TEI infra `120s`); if persistent, verify B0. |
| Container healthy but design tool calls fail with 401/502 | Generator API key wrong/missing in the env file, or provider env block mismatched — see generator section. |
| Unit fails reading environment file | `/etc/blockchain-pattern-mcp/.env` missing or unreadable: recreate per B2 (`root:docker 640`, user in `docker` group). |
| `start request repeated too quickly` | Earlier start failed; inspect `journalctl -u blockchain-pattern-mcp -n 50`, fix, then `systemctl reset-failed blockchain-pattern-mcp` and start again. |
| Image pull fails for `${VERSION}` | Tag not published; check tags endpoints (A1 comment) and use `latest`. |

## Uninstall

```bash
# Path B
sudo systemctl disable --now blockchain-pattern-mcp.service
sudo rm /etc/systemd/system/blockchain-pattern-mcp.service
sudo rm -rf /etc/blockchain-pattern-mcp
# TEI infra — ONLY if no other pattern MCP server on this host uses it
# (stop MCP stacks first: removing it breaks their TEI connectivity)
sudo systemctl disable --now pattern-tei-infra.service
sudo rm /etc/systemd/system/pattern-tei-infra.service
sudo rm -rf /etc/pattern-tei-infra
docker network rm pattern-tei-shared 2>/dev/null || true
sudo systemctl daemon-reload

# Path A
docker compose --env-file docker/.env -f docker/docker-compose.yml down
rm docker/.env
```

## Embedding-index cache

The server embeds every catalogue domain slug once at startup (`_build_retrievers`:
one text per unique slug through the configured embedder). It now snapshots that
dense index to disk and reloads it on the next start, so a restart costs one probe
embedding instead of a full corpus embedding pass.

- **Path**: `EMBEDDING_CACHE`. The image bakes the default
  `/var/cache/blockchain-pattern-mcp/embedding-index` (host runs use
  `~/.config/blockchain-pattern-mcp/embedding-index`); `0` (or
  `false`/`off`/`no`) disables the cache entirely and restores the
  embed-every-start behaviour.
- **Contents**: `manifest.json` (commit marker) plus `docstore.json`,
  `index_store.json`, `default__vector_store.json` and two empty placeholders.
  A directory without `manifest.json` is ignored and rebuilt.
- **Survives image upgrades**: both compose files mount a NAMED volume
  (`blockchain-pattern-mcp-dev-embedding-index` /
  `blockchain-pattern-mcp-systemd-embedding-index`) at that path, so a rebuilt
  or re-pulled image, `docker compose down`/`up`, and a `docker compose down -v`
  of any other stack all keep the snapshot. It is deliberately not inside the
  config mount: `git clean` / a fresh clone / a config re-install can no longer
  take it with them.
  `docker compose down -v` (or `docker volume rm <name>`) is the explicit reset —
  the next start re-embeds the corpus.
  A bare `docker run` gets no volume: pass
  `-v blockchain-pattern-mcp-embedding-index:/var/cache/blockchain-pattern-mcp/embedding-index`
  if you want the cache to outlive that container.
- **Invalidated automatically** by a changed embedding function (provider,
  `base_url`, resolved model name, query/text instruction prefixes), a changed slug
  corpus, or a probe-vector mismatch (a redeployed TEI sidecar serving a different
  model behind an unchanged config). Log lines: `Embedding index cache hit: N slugs,
  0 corpus embed calls (snapshot <cache-dir>)`, `Embedding index cache miss
  (<reason>); embedding corpus`, `Embedding index snapshot written: N slugs (path
  <cache-dir>)` (emitted immediately after the embedding pass, before any other
  startup step) and `Embedding index cache disabled; embedding corpus` when the
  cache is switched off — that case is never reported as a miss.
- **Writability**: the image creates the directory as `1000:1000` before
  `USER 1000:1000`, and Docker copies that ownership into a fresh volume — so a
  new named volume is writable without a chown step. A root-owned read-only
  directory instead logs `Embedding index cache write failed (...)` and the
  server runs cacheless — never failing the start.
- **Single writer**: no locking; run one server process per cache directory
  (the deployment model here — dev and systemd stacks use separate paths).
- **Upgrading from a pre-cache image**: an older container image has no snapshot
  support at all — it re-embeds the corpus every start and logs neither line.
  Re-run B1 to fetch the release image (pull + retag), or `make docker-build`
  if you build the MCP image from source — do NOT `make docker-build-all`
  unless you also want to rebuild both TEI images. Then re-install the compose
  file for your path (B2 for systemd — the volume mount lives there, so skipping
  B2 leaves the new image on a container-layer cache), then recreate the
  container (`docker compose up -d` / `sudo systemctl reload blockchain-pattern-mcp`).
  The first start re-embeds the corpus once and writes the snapshot; later
  restarts are warm.
