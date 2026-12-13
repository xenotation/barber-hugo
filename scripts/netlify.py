"""Use the blog's established origin only for the public production build."""
import os
import subprocess
import sys
from pathlib import Path

primary = 'https://blog.newdegeneration.xyz/'
production = os.environ.get('CONTEXT') == 'production'
url = os.environ['URL' if production else 'DEPLOY_PRIME_URL'].rstrip('/') + '/'
index = production and url == primary
os.environ.update(HUGO_PARAMS_INDEXABLE=str(index).lower(),
                  HUGO_PARAMS_PRIMARYORIGIN=primary,
                  HUGO_PARAMS_NEWSLETTER_NETLIFY='true')
subprocess.run([sys.executable,'scripts/build.py','--base-url',url],check=True)
subprocess.run([sys.executable,'scripts/check.py','--base-url',url],check=True)
