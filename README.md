# 🔐 Simulador de Login em Python

Meu quarto projeto de programação! 🎉

É um sistema de login que roda no terminal. O programa pede usuário e senha, e só libera o acesso quando os dois estão corretos. No final, mostra quantas tentativas foram necessárias.

## Como funciona

- O usuário e a senha corretos ficam guardados em variáveis no começo do código
- O programa pede o usuário e a senha
- Se os dois estiverem certos, mostra "Acesso permitido" e o número de tentativas
- Se algum estiver errado, mostra "Acesso negado" e pede de novo

## O que eu treinei

- `while True` com `break` para repetir até dar certo
- Operador `and` para exigir que duas condições sejam verdadeiras ao mesmo tempo
- `if` e `else` com comparação de texto (`str`) e de número (`int`)
- Contador de tentativas com `+= 1`
- `input()` com `int()`

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Baixe o arquivo `simulador_login.py`
3. Abra o terminal na pasta do arquivo e digite:

```bash
python simulador_login.py
```

Para testar, use o usuário `Hygino` e a senha `123`.

## Exemplo

```
Digite o nome do usuario: Hygino
Digite a senha do usuario: 456
Acesso negado
Digite o nome do usuario: Hygino
Digite a senha do usuario: 123
Acesso permitido
Tentativas: 2
```

## O que aprendi 🧠

- Com `while True`, o loop só termina quando eu uso o `break`. Por isso o `break` fica dentro do `if` de acesso permitido.
- O `and` só dá verdadeiro quando **as duas** partes são verdadeiras: usuário certo **e** senha certa.
- Aqui usei `else` porque só existem dois resultados possíveis (acertou ou errou), então não precisei escrever outra condição.

## ⚠️ Aviso

Esse projeto é só para treino: a senha está escrita direto no código. Em um sistema de verdade, **nunca** se guarda senha assim, e nunca se publica senha real no GitHub.

## O que vem depois

- [ ] Não quebrar se eu digitar uma letra na senha (`try/except`)
- [ ] Bloquear o acesso depois de 3 tentativas erradas
- [ ] Aceitar senhas com letras (usar texto em vez de `int`)
- [ ] Guardar vários usuários com dicionário

---

Feito por **Hygino**, aprendendo um projeto de cada vez 🚀
