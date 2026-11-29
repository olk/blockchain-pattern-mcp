---
title: 'GitHub - ethereum/builder-specs: Specification for the external block builders.
  · GitHub'
id: github-ethereumbuilder-specs-specification-for-the-external-block-builders-githu
tags:
- mev-boost
created: '2026-10-24T10:43:42.020156Z'
updated: '2026-10-24T10:45:20.899955Z'
source: https://github.com/ethereum/builder-specs
source_domain: github.com
fetched_at: '2026-10-24T10:43:42.018701Z'
fetch_provider: builtin
status: draft
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'ethereum Builder API spec: blinded execution header plus value transfer;
  proposer bound on signing; mev-boost/mev-rs/commit-boost multiplexers'
---

GitHub - ethereum/builder-specs: Specification for the external block builders. · GitHub
Skip to content
You signed in with another tab or window.
Reload
to refresh your session.
You signed out in another tab or window.
Reload
to refresh your session.
You switched accounts on another tab or window.
Reload
to refresh your session.
Dismiss alert
main
Branches
Tags
Go to file
Code
Open more actions menu
Latest commit
History
145 Commits
145 Commits
Folders and files
Name
Name
Last commit message
Last commit date
.github/
workflows
.github/
workflows
apis/
builder
apis/
builder
assets
assets
beacon-apis @ 01e99a6
beacon-apis @ 01e99a6
dist
dist
examples
examples
specs
specs
types
types
.gitignore
.gitignore
.gitmodules
.gitmodules
.redocly.yml
.redocly.yml
LICENSE
LICENSE
Makefile
Makefile
README.md
README.md
builder-oapi.yaml
builder-oapi.yaml
index.html
index.html
pyproject.toml
pyproject.toml
spellcheck.yaml
spellcheck.yaml
uv.lock
uv.lock
wordlist.txt
wordlist.txt
View all files
Repository files navigation
Ethereum Builder API Specification
The Builder API is an interface for consensus layer clients to source blocks
built by external entities.
In this repository is the
API specification
along with
specifications for actors in this ecosystem broken out by fork.
Why?
Block building is a specialized activity that requires high fixed costs to be an
efficient validator. This creates an advantage for staking pools as they can
effectively distribute the cost across many validators.
Proposer-builder separation
(PBS) fixes this by splitting the roles of a
validator into block proposing and block building. However, PBS requires
modifications to the Beacon chain and will therefore not be possible at the time
of the merge.
The Builder API is a temporary solution that requires higher trust assumptions
than PBS, but can be fully implemented without modification to the base
protocol. This is done by providing the proposer with a "blind" execution layer
header to incorporate into a block and a "value" amount which will be
transferred to the proposer once they create a block with the aforementioned
header. Once the proposer signs a block with the header, they are bound to the
choice (or risk being slashed due to equivocation). That allows the builder to
reveal the blinded transactions without the possibility of the proposer
tampering with them.
This design is based on the original proposal for trusted external builders:
"MEV-Boost: Merge ready Flashbots Architecture"
.
Builder software
Users will typically connect their CL clients to builders with builder
multiplexers. Please see their respective repositories for more information:
`mev-boost`
`mev-rs`
`commit-boost`
Contributing
The API specification is checked for lint errors before merging pull requests.
Install
`uv`
via curl (recommended over a pip-install as it can self-update and
manage Python versions):
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Install
`redocly`
to lint the OpenAPI specs:
```
npm install -g @redocly/cli
```
and then run:
```
make lint
```
Render API Specification
To render spec in browser, you will simply need an HTTP server to load the
`index.html`
file in root of the repo.
For example:
```
python -m http.server 8080
```
The spec will render at
http://localhost:8080
.
Usage
Local changes will be observable if "dev" is selected in the "Select a
definition" drop-down in the web UI.
It may be necessary to tick the "Disable Cache" box in their browser's developer
tools to see changes after modifying the source.
Releasing
Create and push tag
Make sure
`info.version`
in
`builder-oapi.yaml`
file is updated before
tagging.
CI will create a github release and upload bundled spec file
Add release entrypoint in
`index.html`
In
`SwaggerUIBundle`
configuration (inside
`index.html`
file), add another entry
in
`urls`
field. Entry should be in following format (replace
`<tag>`
with real
tag name from step 1.):
```
{ url: "./releases/<tag>/builder-oapi.json", name: "<tag>" },
```
About
Specification for the external block builders.
ethereum.github.io/builder-specs/
Resources
Readme
CC0-1.0 license
Activity
Custom properties
Stars
236
stars
Watchers
17
watching
Forks
86
forks
Report repository
Releases
Used by
Contributors
Languages
You can’t perform that action at this time.