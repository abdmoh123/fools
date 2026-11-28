FROM mcr.microsoft.com/devcontainers/base:ubuntu

# Installs essentials
RUN apt-get update && apt-get install -y ripgrep fd-find wget stow fzf zoxide

# Make /tmp writeable
RUN chmod 1777 /tmp

USER vscode
