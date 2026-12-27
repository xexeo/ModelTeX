# `examples/` — Standalone ModelTeX-trees Examples

Three standalone TikZ/LaTeX examples compiled with `pdflatex` and rasterized to `docs/*.png`:

- `ex-red-black.tex` — CLRS Red-Black Tree with red/black nodes and `NIL` sentinels alongside an AVL balance-factor left-rotation schema (`\AVLNode`, `\TreeSubtree`, `\TreeRotate`).
- `ex-btree-trie.tex` — Order-4 (2-3-4) multi-key B-Tree with slot-indexed child pointers (`\BTreeNode`, `\BTreeLink`) alongside a character-labeled Prefix Trie with terminal double-circles (`\TrieNode[terminal]`, `\TreeEdge[directed]`).
- `ex-monochrome.tex` — Pure black-and-white (`[monochrome]`) print-ready Red-Black Tree (solid black vs. double-ring white) paired with a Binary Max-Heap and synchronized 1-indexed `\HeapArray`.
