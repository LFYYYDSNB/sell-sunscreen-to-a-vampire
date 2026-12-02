# Entry: sell sunscreen to a vampire, one line. Prints the line exactly.
# Bounty: sell sunscreen to a vampire.
import os

line = 'SPF 5000: the only sunscreen clinically proven to let you attend a beach party, a brunch, and your own reflection — all before noon.'
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(line)
print(line)
