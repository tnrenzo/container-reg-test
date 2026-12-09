from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()
count = 0

PAGE = """
<h1>Hello</h1>
<h1 id="count">0</h1>
<button onclick="fetch('/click', {method: 'POST'})
  .then(r => r.json())
  .then(d => document.getElementById('count').textContent = d.count)">+1</button>
<script>
  fetch('/count').then(r => r.json())
    .then(d => document.getElementById('count').textContent = d.count)
</script>
"""


@app.get("/", response_class=HTMLResponse)
async def page():
    return PAGE


@app.get("/count")
async def get_count():
    return {"count": count}


@app.post("/click")
async def click():
    global count
    count += 1
    return {"count": count}
