import pyperclip
import re

# Regex para telefones brasileiros
phone_re = re.compile(r'''(
    (\(?\d{2}\)?)?        # DDD opcional
    (\s|-|\.)?            # Separador
    (\d{4,5})             # Primeira parte
    (\s|-|\.)             # Separador
    (\d{4})               # Segunda parte
)''', re.VERBOSE)

# Regex para emails
email_re = re.compile(r'''(
    [a-zA-Z0-9._%+-]+
    @
    [a-zA-Z0-9.-]+
    (\.[a-zA-Z]{2,4})
)''', re.VERBOSE)

# Pega texto do clipboard
text = str(pyperclip.paste())

matches = []

# Telefones
for groups in phone_re.findall(text):
    ddd = groups[1]
    parte1 = groups[3]
    parte2 = groups[5]

    if ddd:
        # limpa parênteses se existirem
        ddd_limpo = ddd.replace('(', '').replace(')', '')
        phone_num = f'({ddd_limpo}) {parte1}-{parte2}'
    else:
        phone_num = f'{parte1}-{parte2}'

    matches.append(phone_num)

# Emails
for groups in email_re.findall(text):
    matches.append(groups[0])

# Saída
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Resultados copiados para a área de transferência:')
    print('\n'.join(matches))
else:
    print('Nenhum telefone ou email encontrado.')
