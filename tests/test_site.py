from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import unittest

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs, self.assets, self.h1, self.lang = [], [], [], 0, ''
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if 'href' in a: self.hrefs.append(a['href'])
        if tag == 'link': self.assets.append(a['href'])
        if tag == 'h1': self.h1 += 1
        if tag == 'html': self.lang = a.get('lang')
class PortfolioTest(unittest.TestCase):
    def setUp(self):
        self.raw = (ROOT/'index.html').read_text()
        self.page = Page()
        self.page.feed(self.raw)
    def test_sections_and_ids(self):
        self.assertEqual(len(self.page.ids),len(set(self.page.ids)))
        self.assertTrue({'top','main','projects','experience','research','credentials'} <= set(self.page.ids))
        self.assertEqual(self.page.h1,1)
        self.assertEqual(self.page.lang,'en')
    def test_anchors_and_local_assets(self):
        for link in self.page.hrefs:
            if link.startswith('#'): self.assertIn(link[1:],self.page.ids)
        for asset in self.page.assets:
            self.assertTrue((ROOT/asset).is_file(),asset)
    def test_external_links(self):
        external = [x for x in self.page.hrefs if x.startswith('https:')]
        self.assertTrue({'erp-wms-reconciliation','local-document-organizer','job-tracker-demo'} <= {urlparse(x).path.split('/')[-1] for x in external})
        for x in external:
            self.assertIn(urlparse(x).netloc,{'github.com','www.linkedin.com'})
    def test_privacy_invariants(self):
        self.assertNotIn('mailto:',self.raw)
        self.assertNotIn('tel:',self.raw)
        self.assertEqual(self.raw.count('<script'),1)
        self.assertIn('<script src="assets/hero-motion.js" defer></script>',self.raw)
        self.assertTrue((ROOT/'assets/hero-motion.js').is_file())
        self.assertNotIn('Rheem',self.raw)
        self.assertIn('synthetic data',self.raw)
    def test_pages_configuration(self):
        self.assertTrue((ROOT/'.nojekyll').is_file())
if __name__ == '__main__': unittest.main()
