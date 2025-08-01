#Calculadora de Desconto de Produto. Peça ao usuário que digite a quantidade de produtos a ser adquirido e o valor de cada unidade. Caso a quantidade seja superior a 100 dê desconto de 10%, caso contrário dê desconto de 5%. Exiba o valor inicial do produto, a quantidade solicitada, o desconto por unidade e o valor final a pagar.

QtdProduto = int(input('Digite a quantidade de produtos: '))
ValorUni = float(input('Digite o preço unitário dos produtos: '))
if QtdProduto > 100:
    Desconto = 0.10
else:
    Desconto = 0.5


ValorTotal = QtdProduto * ValorUni
DescontoTotal = (QtdProduto * ValorUni) * Desconto
ValorTotalDesc = ValorTotal - DescontoTotal
DescontoUnit = DescontoTotal / QtdProduto

print(f'O valor inicial de um produto é {ValorUni}, a quantidade solicitada é {QtdProduto}, O desconto por unidade é igual a {DescontoUnit} e o valor final é igual a {ValorTotalDesc}')