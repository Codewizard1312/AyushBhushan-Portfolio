import json,pathlib,unittest,re
from PIL import Image
p=pathlib.Path(__file__).parent/'public'; d=json.loads((p/'projects.json').read_text())
class PortfolioTests(unittest.TestCase):
 def test_count(self): self.assertEqual(len(d),16);self.assertEqual(len(set(x["id"] for x in d)),16)
 def test_exclusions(self): self.assertFalse(set(x['id'] for x in d)&{'MonsoonIQ-MANAV-RACHNA','TechFusion-VAPT-Report','crime_management_system','DocuMind'})
 def test_logo_assets(self):
  logos=json.loads((p/'tools.json').read_text());self.assertEqual(len(logos),28);self.assertTrue(all((p/x['image']).exists() for x in logos))
 def test_flip_cards(self): self.assertEqual((p/'index.html').read_text().count('class="flip-card"'),12)
 def test_contacts(self):
  html=(p/'index.html').read_text();self.assertIn('https://www.linkedin.com/in/ayush-bhushan-408174320/',html);self.assertIn('mailto:ayushbhushan132004@gmail.com',html)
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
