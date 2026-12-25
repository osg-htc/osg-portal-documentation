#!/bin/sh

cd /docs/user-documentation

python3 scripts/link-docs.py

echo "I have built the User Documentation"

cd /docs

python3 scripts/build-config.py

exec zensical "$@" -f mkdocs.build.yml
