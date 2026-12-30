from pathlib import Path
import unittest
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
class MotionMarkup(HTMLParser):
    def __init__(self):
        super().__init__(); self.video=None; self.toggle=None
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='video' and a.get('class')=='hero-motion': self.video=a
        if tag=='button' and a.get('id')=='motion-toggle': self.toggle=a
class MotionTest(unittest.TestCase):
    def test_looping_hero_video_and_poster(self):
        p=MotionMarkup(); p.feed((ROOT/'index.html').read_text(encoding='utf-8'))
        self.assertIsNotNone(p.video)
        for attr in ('muted','loop','playsinline','poster','data-source','aria-hidden'): self.assertIn(attr,p.video)
        for attr in ('poster','data-source'):
            path=ROOT/p.video[attr]; self.assertTrue(path.is_file()); self.assertLess(path.stat().st_size,2_000_000)
    def test_motion_control_and_reduced_motion(self):
        p=MotionMarkup(); p.feed((ROOT/'index.html').read_text(encoding='utf-8'))
        self.assertIsNotNone(p.toggle)
        css=(ROOT/'assets/site.css').read_text(encoding='utf-8'); self.assertIn('prefers-reduced-motion:reduce', css)
        js=(ROOT/'assets/hero-motion.js').read_text(encoding='utf-8'); self.assertIn('prefers-reduced-motion: reduce',js); self.assertIn('video.pause()',js)
