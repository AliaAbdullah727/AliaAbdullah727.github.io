from pathlib import Path
from html import escape
import shutil
root=Path(__file__).resolve().parents[1]; assets=root/'assets'
items=[('clinora','Clinical companion','Clinical tools','Application v1.0'),('nutrition','Child nutrition','Digital health','Web application'),('nomophobia','Digital wellbeing','Questionnaire','Interactive assessment'),('statistics','Statistical analysis','NMP-Q','Correlation structure'),('bank','Bank loan','Excel','Portfolio overview'),('healthcare','Healthcare analytics','Power BI','Visual reporting'),('airbnb','Airbnb data quality','279,712 listings','5,373,143 reviews'),('ipl','IPL case study','SQL','Relational analysis'),('brain','Brain tumor MRI','Computer vision','Image classification'),('malaria','Malaria detection','CNN','Cell classification'),('healthconnect','HealthConnect','0.68 to 0.72','ROC-AUC')]
for i,(slug,title,a,b) in enumerate(items):
 if slug=='bank':continue
 art=''
 if slug=='statistics':
  for y,row in enumerate([[1,.6,.5,.37],[.6,1,.6,.57],[.5,.6,1,.6],[.37,.57,.6,1]]):
   for x,v in enumerate(row):art+=f'<rect x="{420+x*46}" y="{55+y*46}" width="43" height="43" rx="5" fill="#426557" opacity="{v}"/><text x="{441+x*46}" y="{82+y*46}" text-anchor="middle" font-size="13" fill="#172b22">{v:.2f}</text>'
 elif slug=='healthconnect':
  for j,v in enumerate([.68,.72]):art+=f'<rect x="{455+j*90}" y="{235-v*180}" width="55" height="{v*180}" rx="7" fill="{["#8da99a","#986476"][j]}"/><text x="{482+j*90}" y="{225-v*180}" text-anchor="middle" font-size="19">{v}</text>'
 elif i<3:
  art='<rect x="455" y="28" width="135" height="220" rx="20" fill="#fff" stroke="#8da99a" stroke-width="3"/><rect x="472" y="53" width="101" height="40" rx="8" fill="#f0e3e6"/>'+''.join(f'<rect x="472" y="{108+j*35}" width="101" height="23" rx="5" fill="#e4ebe5"/>' for j in range(3))
 else:
  art=''.join(f'<circle cx="{490+65*((j%3)-1)}" cy="{75+65*(j//3)}" r="{18+j%3*5}" fill="none" stroke="{["#8da99a","#986476"][j%2]}" stroke-width="3"/>' for j in range(9))
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 300" font-family="Arial,sans-serif" fill="#35453d"><rect width="720" height="300" rx="16" fill="#faf8f5"/><circle cx="560" cy="145" r="130" fill="#e4ebe5"/><text x="32" y="65" font-size="15" letter-spacing="2" fill="#986476">PROJECT / {i+1:02}</text><text x="32" y="115" font-size="27" font-weight="bold">{escape(title)}</text><text x="32" y="158" font-size="22">{escape(a)}</text><text x="32" y="190" font-size="17">{escape(b)}</text>{art}<text x="32" y="270" font-size="12" fill="#68776d">{"Reported project data" if slug in ("statistics","healthconnect","airbnb") else "Concept illustration"}</text></svg>'
 (assets/f'{slug}.svg').write_text(svg)
