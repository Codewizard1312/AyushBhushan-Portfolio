import json,pathlib,unittest,re
from PIL import Image
p=pathlib.Path(__file__).parent/'public'; d=json.loads((p/'projects.json').read_text())
class PortfolioTests(unittest.TestCase):
 def test_count(self): self.assertEqual(len(d),20);self.assertEqual(len(set(x['id'] for x in d)),20)
 def test_assets(self):
  for x in d:
   with Image.open(p/x['image']) as im:self.assertEqual(im.size,(960,600))
 def test_github(self): self.assertTrue(all(x['repo'].startswith('https://github.com/Codewizard1312/') for x in d))
 def test_live(self): self.assertTrue(all(not x['live'] or x['verification'].startswith('HTTP 200') for x in d))
 def test_reduced_motion(self): self.assertIn('prefers-reduced-motion:reduce',(p/'style.css').read_text())
 def test_directions(self):self.assertIn('animation-direction:reverse',(p/'style.css').read_text());self.assertIn('animation:slide',(p/'style.css').read_text())
 def test_resume(self): self.assertTrue((p/'assets/Ayush-Bhushan-Resume.pdf').read_bytes().startswith(b'%PDF'))
 def test_unique_ids(self):
  ids=re.findall(r'\bid="([^"]+)"',(p/'index.html').read_text());self.assertEqual(len(ids),len(set(ids)))
if __name__=='__main__':unittest.main(verbosity=2)
