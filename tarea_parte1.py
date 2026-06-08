SkU = """
SKU: 32515151jDJASD1924
SKU: 12389719287498124
SKU: JKDFLK893479831749
SKU: fdakf998u3498U(jD(
SKU: aSDJALKSJD189432719
"""
"""
id1 = SkU.split("SKU:")[3]
print(id1)"""

lista_SKU = SkU.split("SKU:")
print(SkU)

ID1 = lista_SKU[1]
ID2 = lista_SKU[2]
ID3 = lista_SKU[3]
ID4 = lista_SKU[4]
ID5 = lista_SKU[5]

cadena_sin_SKU = ID1 + ID2+ ID3 + ID4 +ID5

print(cadena_sin_SKU)
