from Tree import No
from Tree import Tree

arvore = Tree()

valores = [4, 2, 6, 7, 1, 5, 3]

for i in valores:
    arvore.insere(i) 
    
print("\nPré")
arvore.preOrdem()

print("\nIn")
arvore.inOrdem()

print("\nPós")
arvore.posOrdem()