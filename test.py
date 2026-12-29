import json,pathlib,unittest,re
from PIL import Image
p=pathlib.Path(__file__).parent/'public'; d=json.loads((p/'projects.json').read_text())
class PortfolioTests(unittest.TestCase):
 def test_count(self): self.assertEqual(len(d),16);self.assertEqual(len(set(x["id"] for x in d)),16)
 def test_exclusions(self): self.assertFalse(set(x['id'] for x in d)&{'MonsoonIQ-MANAV-RACHNA','TechFusion-VAPT-Report','crime_management_system','DocuMind'})
 def test_logo_assets(self):
  logos=json.loads((p/'tools.json').read_text());self.assertGreaterEqual(len(logos),37);self.assertTrue(all((p/x['image']).exists() for x in logos))
 def test_flip_cards(self): self.assertEqual(len(re.findall(r'class="flip-card(?: [^"]+)?"',(p/'index.html').read_text())),16)
 def test_contacts(self):
  html=(p/'index.html').read_text();self.assertIn('https://www.linkedin.com/in/ayush-bhushan-408174320/',html);self.assertIn('mailto:ayushbhushan132004@gmail.com',html)
 def test_assets(self):
  for x in d:
   with Image.open(p/x['image']) as im:self.assertGreaterEqual(im.width,160);self.assertGreaterEqual(im.height,83);im.verify()
 def test_github(self): self.assertTrue(all(x['repo'].startswith('https://github.com/Codewizard1312/') for x in d))
 def test_live(self): self.assertTrue(all(not x['live'] or x['verification'].startswith('HTTP 200') for x in d))
 def test_reduced_motion(self): self.assertIn('prefers-reduced-motion:reduce',(p/'style.css').read_text())
 def test_directions(self):self.assertIn('animation-direction:reverse',(p/'style.css').read_text());self.assertIn('animation:slide',(p/'style.css').read_text())
 def test_resume(self): self.assertTrue((p/'assets/Ayush-Bhushan-Resume.pdf').read_bytes().startswith(b'%PDF'))
 def test_unique_ids(self):
  ids=re.findall(r'\bid="([^"]+)"',(p/'index.html').read_text());self.assertEqual(len(ids),len(set(ids)))
 def test_filter_ui(self):
  html=(p/'index.html').read_text(); js=(p/'script.js').read_text()
  self.assertNotIn('Browse projects by technology',html);self.assertNotIn("#skills",js);self.assertIn('renderTools()',js)
  for x in d:self.assertTrue(x['documentedTools'])
 def test_journey(self):
  html=(p/'index.html').read_text()
  self.assertIn('id="roadmapProgress"',html);self.assertEqual(html.count('class="roadmap-stop"'),6);self.assertEqual(html.count('data-lane="internship"'),2);self.assertEqual(html.count('data-lane="experience"'),4);self.assertIn('class="roadmap-lanes"',html);self.assertIn('Manav Rachna Student',html);self.assertIn('YBI Foundation Intern',html);self.assertNotIn('Advanced Python Workshop',html);self.assertIn('id="certifications"',html)
  cert=html.split('<section id="certifications"')[1].split('</section>')[0]
  self.assertEqual(cert.count('class="flip-card"'),5);self.assertNotIn('flip-meta',cert);self.assertNotIn('credential-link',cert);self.assertIn('Oracle AI Vector Search Certified Professional',cert);self.assertIn('IBM SkillsBuild',cert)
  brands=json.loads((p/'brand-sources.json').read_text());self.assertTrue(all((p/x['image']).exists() for x in brands.values()))
 def test_expertise_flip(self):
  html=(p/'index.html').read_text();section=html.split('id="expertise"')[1].split('class="tool-heading"')[0]
  self.assertEqual(section.count('class="flip-card expertise-flip"'),2)
  logos=re.findall(r'src="(assets/logos/[^"]+)"',section);self.assertGreaterEqual(len(logos),30);self.assertTrue(all((p/x).is_file() for x in logos))
 def test_no_slogans(self):
  html=(p/'index.html').read_text();js=(p/'script.js').read_text()
  for quote in ['Transforming','From ideas to impact.','Two disciplines.','Learning by building.','build something meaningful','quoteReveal']:self.assertNotIn(quote,html)
  self.assertNotIn('quoteReveal',js);self.assertIn('hero-name',html)
 def test_supplied_brand_and_resume_buttons(self):
  html=(p/'index.html').read_text();self.assertNotIn('Download resume',html);self.assertNotIn('assets/Ayush-Bhushan-Resume.pdf',html);self.assertEqual(html.count('src="assets/logos/manav-rachna.webp"'),2);self.assertNotIn('src="assets/logos/manav-rachna.png"',html)
 def test_supplied_achievement_images(self):
  html=(p/'index.html').read_text();self.assertNotIn('aria-label="Research Internship:',html);self.assertIn('Book Chapter No. 13 · Co-author',html)
  for path in ['assets/achievements/idea-storm.webp','assets/achievements/research-competition.webp','assets/achievements/kidney-book.webp','assets/logos/mrac.webp','assets/logos/ybi.webp','assets/logos/eduskills.webp']:
   self.assertIn(path,html);self.assertTrue((p/path).is_file())
   with Image.open(p/path) as im:im.verify()
 def test_removed_stats_and_mrac_role(self):
  html=(p/'index.html').read_text();js=(p/'script.js').read_text();self.assertNotIn('class="stats wrap"',html);self.assertNotIn("$('#projectCount')",js);self.assertNotIn("$('#liveCount')",js);self.assertNotIn('Executive Committee Member',html);self.assertIn('Technical Lead',html);self.assertIn('10+ Hackathons',html);self.assertIn('assets/logos/microsoft.svg',html);self.assertIn('assets/logos/hackathon.webp',html)
 def test_high_resolution_thumbnails(self):
  for item in d:
   if item['id'] in {'AttendVision-AI','GymFlowAI','RideWise','careerpilot-ai'}:
    with Image.open(p/item['image']) as im:self.assertGreaterEqual(im.width,1200);im.verify()
 def test_hackathon_roadmap(self):
  html=(p/'index.html').read_text();road=html.split('<ol class="roadmap-list">')[1].split('</ol>')[0]
  self.assertEqual(road.count('10+ Hackathons: reveal details'),1);self.assertIn('2024 – Present',road);self.assertNotIn('hackathon-card',html.split('Research &amp; achievements')[1])
 def test_hero_network(self):
  js=(p/'script.js').read_text()
  for token in ['networkNodes','networkEdges','animateNetwork','ResizeObserver','IntersectionObserver','visibilitychange','motion.matches','networkLastTime','requestAnimationFrame(animateNetwork)']:self.assertIn(token,js)
  self.assertNotIn('tick++',js)
if __name__=='__main__':unittest.main(verbosity=2)

