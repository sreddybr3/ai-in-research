```python
dna = "ATGCGTAACGTAGCTAGCTAATCGATCGATGCTAGC"

# Count G characters
g_count = dna.count('G')

# Compute reverse complement
complement_map = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
reverse_complement = ''.join([complement_map[base] for base in reversed(dna)])

print(g_count)
print(reverse_complement)
```
