import json
import os
import pathlib
import subprocess
import sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
def changed_files(base, head):
  result = subprocess.run(
    ["git", "diff", "--name-only", f"{base}...{head}"],
    cwd=ROOT, capture_output=True, text=True, check=True,
  )
  return [line.strip() for line in result.stdout.splitlines() if line.strip()]

def main():
  base, head = sys.argv[1], sys.argv[2]
  registry = json.loads((ROOT / "packages.json").read_text())["packages"]
  files = changed_files(base, head)
  affected = set()
  for name, package in registry.items():
    if any(f.startswith(p) for p in package["paths"] for f in files):
      affected.add(name)
  # A change also affects every package that depends on an affected one. 
  grew = True
  while grew:
    grew = False
    for name, package in registry.items():
      if name not in affected and any(d in affected for d in package["depends_on"]):
        affected.add(name)
        grew = True
  names = sorted(affected)
  summary = f"{len(names)} of {len(registry)} packages affected: {', '.join(names) or 'none'}"
  print(f"{len(files)} changed files")
  print(summary)
  matrix = {
    "package": names, 
    "include": [
      {"package": n, "dir": registry[n]["dir"], "kind": registry[n]["kind"]}
      for n in names
       ],
  }
  with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    output.write(f"matrix={json.dumps(matrix)}\nsummary={summary}\ncount={len(names)}\n")

if __name__ == "__main__":
  main()
           
