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

class RankingChecks(unittest.TestCase):
    def test_refresh_and_fallback(self):
        projects = [dict(name='Beta', stars=2), dict(name='alpha', stars=2), dict(name='Gamma', stars=1)]
        with patch.object(build_site, 'github_stars', lambda p: 9 if p['name']=='Gamma' else 2):
            fresh = build_site.ranked(projects, refresh=True)
        self.assertEqual([p['name'] for p in fresh], ['Gamma', 'alpha', 'Beta'])
        def incomplete(p):
            if p['name']=='Beta':
                raise TimeoutError()
            return 99
        with patch.object(build_site, 'github_stars', incomplete):
            saved = build_site.ranked(projects, refresh=True)
        self.assertEqual([(p['name'],p['stars']) for p in saved], [('alpha',2),('Beta',2),('Gamma',1)])


if __name__ == '__main__':
    unittest.main()
