"""Sincroniza os arquivos .def gerados em scripts/package/ para o pacote, .dtx e .ins."""
import shutil
from pathlib import Path

scripts_dir = Path(__file__).resolve().parent
pkg_dir = scripts_dir.parent
gen_dir = scripts_dir / 'package'

for p in sorted(gen_dir.glob('*.def')):
    shutil.copy2(p, pkg_dir / p.name)

dtx_path = pkg_dir / 'modeltex-3ddice.dtx'
ins_path = pkg_dir / 'modeltex-3ddice.ins'

ink_file = pkg_dir / 'modeltex-3ddice-ink.def'
mtd_files = sorted(pkg_dir.glob('mtd-*.def'))
net_files = sorted(pkg_dir.glob('net-*.def'))
all_defs = [('ink', ink_file)] + [(p.stem, p) for p in mtd_files] + [(p.stem, p) for p in net_files]

guard_blocks = []
for guard, p in all_defs:
    body = p.read_text(encoding='utf8').rstrip('\n')
    guard_blocks.append(f'%<*{guard}>\n{body}\n%</{guard}>')

dtx = dtx_path.read_text(encoding='utf8')
marker = '%<*ink>\n'
end_marker = '\n% \\fi\n\\endinput'
start_idx = dtx.find(marker)
end_idx = dtx.rfind(end_marker)
assert start_idx != -1 and end_idx != -1, 'Could not locate runtime data guard block in modeltex-3ddice.dtx'
new_dtx = dtx[:start_idx] + '\n'.join(guard_blocks) + dtx[end_idx:]
dtx_path.write_text(new_dtx, encoding='utf8')

entries = [
    ('modeltex-3ddice.sty', 'package'),
    ('modeltex-3ddice-tests.tex', 'test'),
    ('modeltex-3ddice-quickref.tex', 'quickref'),
    ('modeltex-3ddice-ink.def', 'ink'),
] + [(p.name, p.stem) for p in mtd_files] + [(p.name, p.stem) for p in net_files]

ins_lines = [
    r'\input docstrip.tex',
    r'\keepsilent',
    r'\askforoverwritefalse',
    r'\nopreamble',
    r'\nopostamble',
]
batch_size = 10
for i in range(0, len(entries), batch_size):
    ins_lines.append(r'\generate{')
    for fname, guard in entries[i:i+batch_size]:
        ins_lines.append(f' \\file{{{fname}}}{{\\from{{modeltex-3ddice.dtx}}{{{guard}}}}}')
    ins_lines.append(r'}')
ins_lines.append(r'\endbatchfile')
ins_path.write_text('\n'.join(ins_lines) + '\n', encoding='utf8')
print(f'Synced {len(all_defs)} .def guards into DTX ({dtx_path.stat().st_size/1024:.1f} KB) and INS ({len(entries)} targets).')
