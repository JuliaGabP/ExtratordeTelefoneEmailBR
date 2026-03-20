# Extrator de Telefones e Emails (BR)

Projeto em Python baseado no livro *Automate the Boring Stuff with Python*, de Al Sweigart (Capítulo 9 – Expressões Regulares).   
Este script automatiza a extração de:
* Números de telefone (formato brasileiro)
* Endereços de email

a partir de textos longos copiados para a área de transferência.

## Funcionalidades
* Detecta números de telefone brasileiros com ou sem DDD
* Suporta formatos como:  
  * `(61) 99999-9999`
  * `61 99999-9999`
  * `99999-9999`
  * `3333-4444`
* Extrai emails válidos
* Copia automaticamente os resultados para o clipboard
* Exibe os dados encontrados no terminal

## Requisitos

* Python 3.x
* Biblioteca `pyperclip`

Instalação:

```bash
pip install pyperclip
```

## Como usar

1. Copie um texto contendo telefones e/ou emails:

```
Meu número é (61) 99999-8888
Telefone fixo: 3333-4444
Email: exemplo@email.com
```

2. Execute o script:

```bash
python phoneAndEmail.py
```

3. Cole o resultado (Ctrl + V):

```
(61) 99999-8888
3333-4444
exemplo@email.com
```

## Como funciona

O script realiza as seguintes etapas:

1. Lê o conteúdo da área de transferência (`pyperclip.paste()`)
2. Usa expressões regulares (`re`) para identificar padrões:
   * Telefones brasileiros
   * Emails
  
3. Formata os telefones no padrão `(DD) 99999-9999`
4. Armazena os resultados em uma lista
5. Copia os dados processados de volta para o clipboard
