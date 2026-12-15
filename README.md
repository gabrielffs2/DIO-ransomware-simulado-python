# Simulação de Ransomware em Python — Projeto Educacional

> ⚠️ **Aviso:** este projeto é uma **simulação para fins de estudo**. Ele deve ser executado
> **somente em ambiente isolado** (máquina virtual ou laboratório próprio), com **dados fictícios**.
> Nunca execute em máquinas de terceiros, redes corporativas ou com arquivos reais.

## 📌 Sobre o projeto

Este projeto foi desenvolvido como parte do desafio **"Simulando um Malware de Captura de Dados
Simples em Python e Aprendendo a se Proteger"** da [DIO](https://dio.me).

O objetivo é entender **como um ransomware funciona por dentro** — criptografia de arquivos,
mensagem de resgate e a chave de descriptografia — para depois compreender **como se proteger**.

A simulação atua apenas sobre a pasta `teste_files`, que contém dados fictícios criados para o estudo.

## ⚙️ Como funciona

O projeto é dividido em dois scripts:

### `ransomware.py`

1. **Backup** — copia `teste_files` para `teste_files_backup` antes de qualquer coisa.
2. **Geração da chave** — cria uma chave com `Fernet` e salva em `chave.key`.
   - Se a chave já existir, ela é mantida (não é sobrescrita).
3. **Busca de arquivos** — percorre `teste_files` com `os.walk`, ignorando arquivos `.key`
   e o próprio script.
4. **Criptografia** — lê cada arquivo, criptografa com a chave e sobrescreve o conteúdo.
5. **Mensagem de resgate** — cria o arquivo `LEIA_ISSO.txt` com o texto da "extorsão" simulada.

### `descriptografar.py`

1. Carrega a chave de `chave.key`.
2. Percorre `teste_files`, descriptografa cada arquivo e restaura o conteúdo original.
3. Arquivos que não estiverem criptografados são ignorados (`InvalidToken`), sem interromper o processo.

### Sobre o `Fernet`

O `Fernet` é uma implementação de criptografia **simétrica** da biblioteca `cryptography`:

- a **mesma chave** criptografa e descriptografa;
- usa AES-128 no modo CBC + HMAC-SHA256 para garantir confidencialidade e integridade;
- o resultado é um token em Base64, por isso o arquivo criptografado parece uma sequência aleatória.

Sem a chave, o conteúdo não pode ser recuperado — é exatamente esse o princípio usado por ransomwares reais.

## 📁 Estrutura do projeto

```text
malware-simulado-python/
├── ransomware.py          # script de criptografia
├── descriptografar.py     # script de restauração
├── teste_files/           # arquivos fictícios usados no teste
│   ├── dados_confidenciais
│   └── senhas.txt
├── images/                # capturas de tela da demonstração
├── requirements.txt       # dependências do projeto
├── README.md
└── .gitignore
```

Arquivos gerados em tempo de execução (não versionados):

- `chave.key` — chave de criptografia
- `teste_files_backup/` — cópia de segurança dos originais
- `LEIA_ISSO.txt` — mensagem de resgate simulada

## ✅ Requisitos

- Python 3.8 ou superior
- Biblioteca `cryptography` (listada em [`requirements.txt`](./requirements.txt))

```bash
pip install -r requirements.txt
```

## ▶️ Como executar

1. Crie a pasta `teste_files` com arquivos de teste (dados fictícios).
2. Execute a criptografia:

```bash
python ransomware.py
```

Saída esperada:

```text
Backup criado em teste_files_backup
A chave já existe. Mantendo a atual.
Ransomware executado! Arquivos criptografados!
```

> Na **primeira execução** a mensagem `A chave já existe...` não aparece: ela só é exibida
> quando a `chave.key` já foi criada em uma execução anterior.

3. Execute a restauração:

```bash
python descriptografar.py
```

Saída esperada:

```text
Arquivos restaurados com sucesso!
```

## 🖼️ Demonstração

### Código

| Criptografia (`ransomware.py`) | Restauração (`descriptografar.py`) |
|---|---|
| ![Script de criptografia](images/01-ransomware-py.png) | ![Script de restauração](images/02-descriptografar-py.png) |

### Execução

![Execução do ransomware e restauração dos arquivos](images/03-demonstracao.png)

## 🚫 O que este projeto **não** faz

Para manter o caráter educacional e seguro, a simulação:

- não se espalha pela rede;
- não cria persistência (não inicia com o sistema);
- não se oculta de antivírus;
- não envia dados para lugar nenhum;
- não criptografa nada fora da pasta `teste_files`;
- não usa dados reais.

## 🛡️ Como se proteger de um ransomware

- **Backup 3-2-1**: três cópias, em dois tipos de mídia, uma delas offline ou fora da rede.
- **Antivírus/EDR atualizado**, com proteção contra ransomwares.
- **Não abrir anexos ou links suspeitos** — a principal porta de entrada é o phishing.
- **Menor privilégio**: o usuário não deve ter acesso de administrador para tarefas do dia a dia.
- **Atualizações de sistema e aplicativos** em dia.
- **MFA** nas contas importantes.
- **Monitoramento de alterações em massa** em arquivos e compartilhamentos.
- **Segmentação de rede**, para limitar o alcance de uma infecção.
- **Treinamento e conscientização** das pessoas.

## 🧠 Aprendizados

- Como a criptografia simétrica funciona na prática com `Fernet`.
- Por que a chave é o ponto crítico de um ransomware.
- Como `os.walk` pode ser usado para percorrer diretórios.
- A importância do backup antes de qualquer operação destrutiva.
- Como detectar o padrão "criptografia em massa + mensagem de resgate" (antivírus e EDR).

## 🔜 Próximos passos

- Adicionar um **keylogger educacional**, com captura local em arquivo `.txt` e discussão de
  furtividade e envio por e-mail, junto com as defesas correspondentes.

## 👤 Autor

**Gabriel Fazio** — [@gabrielffs2](https://github.com/gabrielffs2)

Estudante de cibersegurança na DIO.

---

Projeto educacional. Não use este código para prejudicar ninguém.
