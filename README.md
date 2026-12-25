[![Validate static MkDocs pages](https://github.com/osg-htc/osg-portal-documentation/actions/workflows/validate-mkdocs.yml/badge.svg)](https://github.com/osg-htc/osg-portal-documentation/actions/workflows/validate-mkdocs.yml)

# Static Documentation Website 

If you are here to edit something you are likely in the wrong place. 

To edit the OSG Portal look here -> https://github.com/osg-htc/osg-portal

To edit User Documentation look here -> https://github.com/osg-htc/user-documentation

## For the Minority

This repository hosts the code for building the static [Zensical](https://zensical.org) website that is hosted at portal.osg-htc.org/documentation. 

All new commits to master are built into a static site found on the ```static``` branch, which is then pulled into the osg-portal.

Changes you should be making here include:
- HTML Templates

**There is 0 reason to touch the ```./user-documentation``` folder from this repo** 

If you are looking to change the following look in [here](https://github.com/osg-htc/user-documentation):
- CSS
- Documentation
- Website Layout

### Development

```shell
pip install -r requirements.txt
python scripts/build-config.py
zensical serve -f mkdocs.build.yml
```

### llms.txt

The build also writes `llms.txt`, `llms-full.txt`, and a Markdown copy of each page for AI assistants. 
`scripts/build-config.py` derives the page list from the navigation, so there is nothing to maintain here. To 
change the introduction, edit `data/configs/ospool-llms.md` in user-documentation.

### Test Links Locally

```shell
# Build the site into /site directory
python scripts/build-config.py
zensical build -f mkdocs.build.yml

# Test the links
docker run --rm -it \
  -v $(pwd)/site:/src \
  klakegg/html-proofer:3.19.2 \
  --allow-hash-href --check-html --empty-alt-ignore --disable-external
```

#### Deploying new Testing Images

To facilitate developing the user-documentation on update of this repo you should push new containers
so that they can be used for dev.

```shell
docker build --platform linux/amd64 -t hub.opensciencegrid.org/opensciencegrid/osg-portal-documentation:latest .
docker push hub.opensciencegrid.org/opensciencegrid/osg-portal-documentation:latest
```