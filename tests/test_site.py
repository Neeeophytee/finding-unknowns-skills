"""Verify that interactive project bundles preserve the existing OSS directory."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts import build_site

class SiteChecks(unittest.TestCase):
    def test_catalog_and_static_app_routes(self):
        with tempfile.TemporaryDirectory() as directory:
            output = build_site.build(directory)
            projects = build_site.load_projects()
            for project in projects:
                self.assertTrue((output / (project['slug']+'.html')).is_file())
            page = (output / 'pq-passkey-check.html').read_text()
            self.assertIn('/pq-passkey-check/assets/app.js', page)
            self.assertNotIn('src="./assets/', page)
            self.assertTrue((output / 'pq-passkey-check/assets/app.js').is_file())
            self.assertIn('smukh/pq-passkey-check', (output / 'index.html').read_text())
            self.assertIn('https://oss.flowstacks.xyz/pq-passkey-check', (output / 'sitemap.xml').read_text())

    def test_incomplete_bundle_is_rejected(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as output:
            root = Path(root)
            (root / 'site').mkdir()
            (root / 'site/index.html').write_text('{{body}}')
            for name in ['styles.css', 'icon.svg']:
                (root / 'site' / name).write_text('')
            project = next(p for p in build_site.load_projects() if p['slug']=='pq-passkey-check')
            with patch.object(build_site, 'ROOT', root), patch.object(build_site, 'load_projects', return_value=[project]):
                with self.assertRaisesRegex(ValueError, 'complete bundle'):
                    build_site.build(output)

if __name__ == '__main__':
    unittest.main()
