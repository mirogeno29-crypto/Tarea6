
SkU = '''SKU: 32515151jDJASD1924
SKU: 12389719287498124
SKU: JKDFLK893479831749
SKU: fdakf998u3498U(jD(
SKU: aSDJALKSJD189432719'''
print(SkU)

lista_SKU = SkU.split("SKU: ")
lista_SKU.pop(0)

for i in lista_SKU:
    print(f"'{i.strip()}'")
    
    
def saludo_willian():
    print("hola wilian")
    
def saludo_william():
    print("hola william")
    
saludo_willian = saludo_william

saludo_willian()