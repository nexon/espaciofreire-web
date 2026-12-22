"""Ejecuta el JS de index.html con un DOM falso e imprime las cifras. Uso: python3 tools/check.py"""
import re, subprocess, os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h=open(os.path.join(root,'index.html')).read()
s=re.findall(r'<script>\n\{(.*)\}\n</script>',h,re.S)[0]
stub="""const store={};const mk=()=>({set innerHTML(v){this.v=v},get innerHTML(){return this.v},set textContent(v){this.t=v},get textContent(){return this.t}});
const document={getElementById:id=>store[id]=store[id]||mk(),querySelector:q=>store[q]=store[q]||mk()};\n"""
js=stub+s+"\nconsole.log(store.figs.innerHTML.replace(/<[^>]+>/g,' ').replace(/\\s+/g,' '));console.log(store.rt.t);console.log(store.tally.innerHTML.replace(/<[^>]+>/g,' ').replace(/\\s+/g,' '));console.log('promesas',store['pr-n'].t)"
open('/tmp/_check.js','w').write(js); subprocess.run(['node','/tmp/_check.js'],check=True)
