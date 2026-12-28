from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
p=Path(__file__).parent/'public/assets'
c=canvas.Canvas(str(p/'Ayush-Bhushan-Resume.pdf'),pagesize=A4)
w,h=A4;y=h-55
c.setFont('Helvetica-Bold',23);c.drawString(42,y,'AYUSH BHUSHAN');y-=23
c.setFont('Helvetica',12);c.drawString(42,y,'AI/ML Engineer | Data Analyst');y-=19
c.setFont('Helvetica',10);c.setFillColor(HexColor('#245888'));c.drawString(42,y,'github.com/Codewizard1312');c.linkURL('https://github.com/Codewizard1312',(42,y-2,190,y+11));y-=27
def sec(t):
 global y
 c.setFillColor(HexColor('#14213b'));c.setFont('Helvetica-Bold',11);c.drawString(42,y,t.upper());c.setStrokeColor(HexColor('#8296b8'));c.line(42,y-5,w-42,y-5);y-=19
def line(t,bold=False):
 global y
 c.setFillColor(HexColor('#151923'));c.setFont('Helvetica-Bold' if bold else 'Helvetica',10)
 for l in simpleSplit(t,'Helvetica-Bold' if bold else 'Helvetica',10,w-84):
  c.drawString(42,y,l);y-=14
 y-=3
sec('Education');line('Manav Rachna International Institute of Research & Studies',True);line('B.Tech Computer Science & Engineering (AI/ML specialization), expected 2028')
sec('Technical skills');line('Python, SQL, R, Pandas, NumPy, scikit-learn, Power BI, Tableau, Excel, OpenCV, NLP, predictive modeling, data visualization, FastAPI, Git')
sec('Selected projects');line('RiskLens | Power BI, SQL, Python',True);line('Designed a banking risk analytics portfolio with reproducible synthetic datasets, predictive modeling, explainability and business intelligence dashboards.')
line('CivicConnect | NLP, FastAPI, Next.js, Supabase',True);line('Built a civic technology prototype with TF-IDF complaint classification, document extraction and curated source retrieval.')
line('EpiScope 360 | Tableau, DuckDB, Python',True);line('Developed a historical epidemiological analytics project with portable data extracts, SQL queries and forecasting evaluation.')
line('CareerPilot | NLP, PostgreSQL, Python',True);line('Designed a career platform with hybrid search, resume extraction and recommendation workflows.')
sec('Leadership and training');line('MRAC Executive Committee - organized AI Treasure Hunt and computer vision workshop.',True);line('ISRO Outreach - AI/ML for Geodata Analysis; EduSkills - Ethical Hacking virtual internship.')
sec('Certifications and achievements');line('Anthropic Claude Academy: Claude 101, Building with Claude API, AI Fluency; DataCamp: Introduction to R; Infosys Springboard: Machine Learning Fundamentals.')
line('Idea Storm: first prize (2025); research-oriented project: second prize (2026).')
sec('Research');line('Book chapter on AI-driven diagnosis and treatment approaches for kidney cancer - accepted; publication status not independently verified.')
c.showPage();c.save()
for filename,width,height in [('Ayush-Bhushan-LinkedIn.png',1200,627),('Ayush-Bhushan-GitHub-Banner.png',1280,640)]:
 im=Image.new('RGB',(width,height),'#090c15');d=ImageDraw.Draw(im)
 for j in range(height): d.line((0,j,width,j),fill=(9+j//100,12+j//75,21+j//45))
 for i in range(8):
  a=13*i; d.ellipse((width-440+a,78+a,width-40-a,height-78-a),outline='#2a406c',width=2)
 for i in range(8):
  x=width-260+i*19;y=130+(i*67)%300;d.ellipse((x-5,y-5,x+5,y+5),fill='#69e6dc')
 f=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
 d.text((65,83),'AYUSH BHUSHAN',font=f(31),fill='#9fb1ff')
 d.text((65,190),'Transforming Data',font=f(55),fill='#f0f3f9')
 d.text((65,254),'into Intelligence.',font=f(55),fill='#7fe9df')
 d.text((65,360),'AI/ML Engineer  |  Data Analyst',font=f(29),fill='#b6c4de')
 d.text((65,height-95),'20 PROJECTS  /  MACHINE LEARNING  /  ANALYTICS',font=f(19),fill='#a3b1c6')
 im.save(p/filename)
