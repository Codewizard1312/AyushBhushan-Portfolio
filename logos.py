import urllib.request,concurrent.futures,pathlib,json
base=pathlib.Path('public/assets/logos')
dev='https://raw.githubusercontent.com/devicons/devicon/master/icons/'
simple='https://cdn.simpleicons.org/'
items=[
 ('Python','python',dev+'python/python-original.svg'),('R','r',dev+'r/r-original.svg'),('PostgreSQL','postgresql',dev+'postgresql/postgresql-original.svg'),('Excel','excel','https://raw.githubusercontent.com/vscode-icons/vscode-icons/master/icons/file_type_excel.svg'),('Power BI','powerbi','https://raw.githubusercontent.com/microsoft/PowerBI-Icons/main/SVG/Power-BI.svg'),('Tableau','tableau','https://raw.githubusercontent.com/Codewizard1312/Codewizard1312/main/assets/tableau.svg'),('Pandas','pandas',dev+'pandas/pandas-original.svg'),('NumPy','numpy',dev+'numpy/numpy-original.svg'),('Matplotlib','matplotlib',dev+'matplotlib/matplotlib-original.svg'),('Plotly','plotly',dev+'plotly/plotly-original.svg'),('Scikit-learn','scikitlearn',dev+'scikitlearn/scikitlearn-original.svg'),('TensorFlow','tensorflow',dev+'tensorflow/tensorflow-original.svg'),('PyTorch','pytorch',dev+'pytorch/pytorch-original.svg'),('OpenCV','opencv',dev+'opencv/opencv-original.svg'),('Jupyter','jupyter',dev+'jupyter/jupyter-original.svg'),('Hugging Face','huggingface',dev+'huggingface/huggingface-original.svg'),('FastAPI','fastapi',dev+'fastapi/fastapi-original.svg'),('Next.js','nextjs',dev+'nextjs/nextjs-original.svg'),('React','react',dev+'react/react-original.svg'),('TypeScript','typescript',dev+'typescript/typescript-original.svg'),('Supabase','supabase',dev+'supabase/supabase-original.svg'),('Docker','docker',dev+'docker/docker-original.svg'),('Git','git',dev+'git/git-original.svg'),('Vercel','vercel',dev+'vercel/vercel-original.svg'),('Azure','azure',dev+'azure/azure-original.svg'),('GitHub','github',dev+'github/github-original.svg'),('LinkedIn','linkedin',dev+'linkedin/linkedin-original.svg'),('DuckDB','duckdb',dev+'duckdb/duckdb-original.svg')]
def get(t):
 name,slug,url=t
 try:
  with urllib.request.urlopen(url,timeout=15) as r: data=r.read()
  if b'<svg' not in data[:2000]:raise ValueError('not svg')
  (base/(slug+'.svg')).write_bytes(data);return {'name':name,'image':'assets/logos/'+slug+'.svg','source':url,'slug':slug}
 except Exception as e:print('FAILED',name,str(e)[:150]);return None
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex: results=list(ex.map(get,items))
data=[x for x in results if x]
pathlib.Path('public/tools.json').write_text(json.dumps(data,indent=2))
print('LOGOS',len(data),[x['name'] for x in data])
