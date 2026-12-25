FROM python:3.13-slim

WORKDIR /docs

COPY requirements.txt /tmp/requirements.txt
# python-frontmatter is needed by user-documentation/scripts/link-docs.py
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt python-frontmatter==1.0.0

ADD images/ /docs/images
ADD overrides/ /docs/overrides
COPY mkdocs.yml /docs/
COPY scripts/build-config.py /docs/scripts/build-config.py

COPY scripts/entrypoint.sh /entrypoint.sh
RUN chmod 755 /entrypoint.sh

EXPOSE 8000
ENTRYPOINT ["sh", "/entrypoint.sh"]
CMD ["serve", "--dev-addr=0.0.0.0:8000"]
