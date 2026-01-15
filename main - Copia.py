
from PyPDF2 import PdfReader

numeronota = input('Digite o numero da nota:')
nota = 'nfe_' + numeronota + '.pdf'
pdf = open(nota, 'rb')
reader = PdfReader(pdf)
paginas = reader.pages[0]
texto = paginas.extract_text()
lista = texto.split()
#print(lista)

# Encontra o nome do Cliente
indices = []
for i in range(len(lista)):
    if 'SAÍDA' in lista[i]:
        indices.append(i)

# Find the index of the element
index = lista.index('SAÍDA')

# Get the last three elements in the list that are strings
nomecliente = []
for i in range(index + 1, len(lista)):
    if isinstance(lista[i], str):
        nomecliente.append(lista[i])
    if len(nomecliente) == 25:
        del nomecliente[0:10]
        break

nome1 = nomecliente[0]
nomefinal1 = nome1[5:]
nomecliente[0] = nomefinal1
print(nomefinal1)

# Find the index of the element that contains the string endereco
abbreviations = ['R C ', 'VIA', 'AE,','RUA', 'Rua','R', 'R.', 'PRAÇA', 'PÇA','Q', 'AV', 'AV.', 'AV.HENRY', 'ROD', 'RODOVIA', 'ESTR', 'EST', 'ESTRADA', 'QUADRA','LARGO', 'BR.', 'CNJ', 'ADE', 'CNH', 'CSE', 'SETOR', 'AVENIDA', 'QNH', 'SHN', 'TRAVESSA', 'TRAV', 'ADE', 'FL', 'BECO', 'LADEIRA', 'LAD', 'LAD.', 'ALAMEDA', 'VIELA', "V", "V.",'ALA.', 'ALA', 'C']

index = -1
for abbr in abbreviations:
    if abbr in nomecliente:
      index = nomecliente.index(abbr) + 1
      nome1 = nomecliente[:index - 1]
      break

# Remove the element that contains 'FRETE' and the last three elements
if index != -1:
    nomecliente = nomecliente[:index - 1]
#nomecliente=nomecliente[0:5]
print(nomecliente)

nomec = ' '.join(nomecliente)

print('Nome do cliente: ')
print(nomec)

# -----------------------------------------------------


# Encontra o nome da Transportadora
indices = []
for i in range(len(lista)):
    if lista[i] == 'TRANSPORTADOR':
        indices.append(i)

# Find the index of the element
index = lista.index('TRANSPORTADOR')

# Get the last three elements in the list that are strings
nometransportadora = []
for i in range(index + 1, len(lista)):
    if isinstance(lista[i], str):
        nometransportadora.append(lista[i])
    if len(nometransportadora) == 15:
        del nometransportadora[0:6]
        break

# Find the index of the element that contains the string 'FRETE'
index = -1
for i in range(len(nometransportadora)):
    if 'FRETE' in nometransportadora[i]:
        index = i + 1
        nome = nometransportadora[index - 1]
        nomefinal = nome[:-5]
        nometransportadora[index - 1] = nomefinal
        break

    # Remove the element that contains 'FRETE' and the last three elements
if index != 0:
    del nometransportadora[index:]
#print (lista)
nometransp = ' '.join(nometransportadora)

print('Nome da Transportadora: ')
print(nometransp)

# ------------------------------------------------------------
#print (lista)

# Endereço Transportadora
indices = []

for i in range(len(lista)):
    if lista[i] == 'ENDEREÇO':
        indices.append(i)
        x = len(indices) - 1
index = indices[x]
#print (index)
# print(index)

endtransportadora = []
for i in range(index + 1, len(lista)):
    if isinstance(lista[i], str):
        endtransportadora.append(lista[i])
    if len(endtransportadora) == 15:
        break

# Find the index of the element that contains the string 'FRETE'
index = -1
for i in range(len(endtransportadora)):
    if 'MUNICÍPIO' in endtransportadora[i]:
        index = i + 1
        nome2 = endtransportadora[index - 1]
        nomefinal2 = nome2[:-9]
        endtransportadora[index - 1] = nomefinal2
        break

for i in range(len(endtransportadora)):
    if 'INSCRIÇÃO' in endtransportadora[i]:
        index = i + 1
        nome3 = endtransportadora[index - 1]
        nomefinal3 = nome3[:-9]
        endtransportadora[index - 1] = nomefinal3
        break

for i in range(len(endtransportadora)):
    if 'UF' in endtransportadora[i]:
        index = i + 1
        nome4 = endtransportadora[index - 1]
        nomefinal4 = nome4[:-2]
        endtransportadora[index - 1] = nomefinal4
        break

if index != 0:
    del endtransportadora[index + 1:]

end = ' '.join(endtransportadora)
print('Endereço da transportadora:')
print(end)

# ----------------------------------------------------

# Encontra quantidade e Peso

indices1 = []
for i in range(len(lista)):
    if lista[i] == 'QUANTIDADE':
        indices1.append(i)
# Find the index of the element
index = lista.index('QUANTIDADE')

# print(index)

quant = []
for i in range(index + 1, len(lista)):
    if isinstance(lista[i], str):
        quant.append(lista[i])
    if len(quant) == 1:
        break

for i in range(len(quant)):
    if 'ESPÉCIE' in quant[0]:
        quantexata = quant[0]
        quantexata1 = quantexata[:-7]
        break

print('Quantidade de Caixas:')
print(quantexata1)

indices1 = []
for i in range(len(lista)):
    if lista[i] == 'LÍQUIDO':
        indices1.append(i)

# Find the index of the element
index = lista.index('LÍQUIDO')

peso = []
for i in range(index + 1, len(lista)):
    if isinstance(lista[i], str):
        peso.append(lista[i])
    if len(peso) == 1:
        pesot = peso[0]
        break

print('Peso:')
print(pesot)

# --------------------------------------------------------------
from fpdf import FPDF

pdf = FPDF()
pdf.set_margins(5, 5, 5)
pdf.add_page()
pdf.set_font("helvetica", "B", 11)
pdf.cell(200, 10, 'COMPROVANTE DE ENTREGA NA TRANSPORTADORA', 1, 2, 'C')
pdf.set_font("helvetica", 'B', 12)
pdf.cell(130, 8, 'Nota Fiscal nº: ' + numeronota, 1, 0)
pdf.set_font("helvetica", '', 7)
pdf.cell(60, 8,'            CARIMBO RECEBIMENTO', 0, 1, 'C')
pdf.set_font("helvetica", 'B', 10)
pdf.cell(130, 8, 'Cliente: ' + nomec, 1, 2)
pdf.set_font("helvetica", '', 10)
# pdf.cell(40, 40, 'CARIMBO', 1, 1, 'C')
pdf.cell(130, 8, 'Transportadora: ' + nometransp, 1, 2)
pdf.cell(130, 8, 'Endereço: ' + end, 1, 2)
# pdf.cell()
pdf.set_font("helvetica", 'B', 12)
pdf.cell(130, 8, 'Volume: ' + quantexata1, 1, 2)
pdf.set_font("helvetica", '', 10)
pdf.cell(65, 8, 'Peso Bruto: ' + pesot, 1, 0)
pdf.cell(65, 8, 'Peso Líquido: ' + pesot, 1, 2)
obs = input('Observações?')
pdf.set_font("helvetica", 'B', 12)
pdf.cell(-65)
pdf.cell(200, 8, 'Observações: ' + obs, 1, 2)
pdf.cell(200, -56, '', 1, 2, 'R')

# pdf.cell(40, 40, 'CARIMBO', 1, 0, 'C')

file = 'canhoto_'+ numeronota +'.pdf'

pdf.output(file)