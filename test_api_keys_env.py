import os, subprocess, sys
# Fail-closed: sem API_KEYS o modulo nao importa/sobe.
env = {k: v for k, v in os.environ.items() if k != "API_KEYS"}
r = subprocess.run([sys.executable, "-c", "import main"], cwd=os.path.dirname(__file__), env=env, capture_output=True, text=True)
assert r.returncode != 0 and "API_KEYS" in (r.stderr + r.stdout), r.stderr
print("fail-closed ok (requer fastapi/httpx instalados para importar main)")
