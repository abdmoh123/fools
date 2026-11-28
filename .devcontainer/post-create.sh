#!/usr/bin/env bash
set -euo pipefail

# Make /tmp writeable again (some feature was overriding the Dockerfile)
sudo chmod 1777 /tmp

# Make github ssh server trusted
mkdir -p ~/.ssh && ssh-keyscan github.com >> ~/.ssh/known_hosts

# Install mise project packages
mise trust
mise install
