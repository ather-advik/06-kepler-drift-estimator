import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate along-track drift from a small semimajor-axis error using first-order circular-orbit sensitivity.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
