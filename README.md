# Simulação de Malware em Python — Projeto Educacional

> ⚠️ **Aviso:** este projeto é uma **simulação para fins de estudo**. Ele deve ser executado
> **somente em ambiente isolado** (máquina virtual ou laboratório próprio), com **dados fictícios**.
> Nunca execute em máquinas de terceiros, redes corporativas ou com arquivos reais.

## Índice

- [Sobre o projeto](#sobre-o-projeto)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Requisitos](#requisitos)
- [Parte 1: Ransomware](#parte-1-ransomware)
- [Parte 2: Keylogger](#parte-2-keylogger)
- [O que este projeto não faz](#o-que-este-projeto-não-faz)
- [Como se proteger](#como-se-proteger)
- [Aprendizados](#aprendizados)
- [Autor](#autor)

## Sobre o projeto

Este projeto foi desenvolvido como parte do desafio **"Simulando um Malware de Captura de Dados
Simples em Python e Aprendendo a se Proteger"** da [DIO](https://dio.me).

O objetivo é entender **como um malware funciona por dentro** — criptografia de arquivos no
ransomware e captura de teclas no keylogger — para depois compreender **como se proteger**.

O repositório está dividido em duas pastas, uma para cada parte:

| Parte | Pasta | Arquivos | O que faz |
|---|---|---|---|
| **1. Ransomware** | [`ransomware/`](./ransomware) | [`ransomware.py`](./ransomware/ransomware.py), [`descriptografar.py`](./ransomware/descriptografar.py) | criptografa os arquivos de `teste_files` e permite restaurá-los |
| **2. Keylogger** | [`keylogger/`](./keylogger) | [`keylogger.py`](./keylogger/keylogger.py), [`keylogger.pyw`](./keylogger/keylogger.pyw), [`keylogger_email.py`](./keylogger/keylogger_email.py) | captura teclas localmente, em modo furtivo (`.pyw`) e por e-mail |

As três versões do keylogger:

- **`keylogger.py`** — captura local com console; grava as teclas em `log.txt`.
- **`keylogger.pyw`** — mesma captura em versão furtiva: roda com `pythonw`, **sem janela de console**.
- **`keylogger_email.py`** — captura em memória e envia o texto por e-mail a cada 60 segundos;
  as credenciais vêm de variáveis de ambiente (nenhuma senha no código).

A simulação atua apenas sobre a pasta `ransomware/teste_files` e sobre o arquivo de log local,
com dados fictícios criados para o estudo.

## Estrutura do projeto

```text
malware-simulado-python/
├── ransomware/
│   ├── ransomware.py          # criptografa os arquivos de teste
│   ├── descriptografar.py     # restaura os arquivos
│   └── teste_files/           # arquivos fictícios usados no teste
│       ├── dados_confidenciais
│       └── senhas.txt
├── keylogger/
│   ├── keylogger.py           # captura local com console
│   ├── keylogger.pyw          # captura local furtiva — sem janela de console
│   └── keylogger_email.py     # captura + envio por e-mail (credenciais via ambiente)
├── images/
│   ├── ransomware/            # prints da parte 1
│   └── keylogger/             # prints da parte 2
├── requirements.txt           # dependências do projeto
├── README.md
└── .gitignore
```

Arquivos gerados em tempo de execução (não versionados):

- `ransomware/chave.key` — chave de criptografia
- `ransomware/teste_files_backup/` — cópia de segurança dos originais
- `ransomware/LEIA_ISSO.txt` — mensagem de resgate simulada
- `keylogger/log.txt` — teclas capturadas pelo keylogger local

## Requisitos

- Python 3.8 ou superior
- Bibliotecas `cryptography` e `pynput` (listadas em [`requirements.txt`](./requirements.txt))

```bash
pip install -r requirements.txt
```

## Parte 1: Ransomware

### Como funciona

#### `ransomware/ransomware.py`

1. **Backup** — copia `teste_files` para `teste_files_backup` antes de qualquer coisa.
2. **Geração da chave** — cria uma chave com `Fernet` e salva em `chave.key`. Se a chave já existir, ela é mantida (não é sobrescrita).
3. **Busca de arquivos** — percorre `teste_files` com `os.walk`, ignorando arquivos `.key` e o próprio script.
4. **Criptografia** — lê cada arquivo, criptografa com a chave e sobrescreve o conteúdo.
5. **Mensagem de resgate** — cria o arquivo `LEIA_ISSO.txt` com o texto da "extorsão" simulada.

#### `ransomware/descriptografar.py`

1. Carrega a chave de `chave.key`.
2. Percorre `teste_files`, descriptografa cada arquivo e restaura o conteúdo original.
3. Arquivos que não estiverem criptografados são ignorados (`InvalidToken`), sem interromper o processo.

#### Sobre o `Fernet`

O `Fernet` é uma implementação de criptografia **simétrica** da biblioteca `cryptography`:

- a **mesma chave** criptografa e descriptografa;
- usa AES-128 no modo CBC + HMAC-SHA256 para garantir confidencialidade e integridade;
- o resultado é um token em Base64, por isso o arquivo criptografado parece uma sequência aleatória.

Sem a chave, o conteúdo não pode ser recuperado — é exatamente esse o princípio usado por ransomwares reais.

### Como executar

> Os scripts usam caminhos relativos, então execute cada um **de dentro da pasta `ransomware/`**.

1. A pasta `ransomware/teste_files` já vem com arquivos fictícios de teste. Se quiser, troque o conteúdo deles por outros dados fictícios.
2. Entre na pasta `ransomware` e execute a criptografia:

```bash
cd ransomware
python ransomware.py
```

Saída esperada (primeira execução):

```text
Backup criado em teste_files_backup
Ransomware executado! Arquivos criptografados!
```

> Se você executar de novo, aparecem também as mensagens `Backup já existe. Mantendo o backup atual.`
> e `A chave já existe. Mantendo a atual.` — os arquivos gerados nas execuções anteriores são preservados.

3. Ainda na pasta `ransomware`, execute a restauração:

```bash
python descriptografar.py
```

Saída esperada:

```text
Arquivos restaurados com sucesso!
```

> A restauração precisa da `chave.key` gerada pelo `ransomware.py`. Se ela não existir, o script
> avisa e encerra sem alterar os arquivos.

### Demonstração

**Código:**

| Criptografia (`ransomware.py`) | Restauração (`descriptografar.py`) |
|---|---|
| ![Código do ransomware](images/ransomware/01-codigo-criptografia.png) | ![Código do descriptografar](images/ransomware/02-codigo-restauracao.png) |

**Execução:**

![Execução do ransomware e restauração dos arquivos](images/ransomware/03-execucao.png)

> As imagens foram capturadas durante a aula. O código final e revisado está na pasta `ransomware/`.

## Parte 2: Keylogger

### Como funciona

#### `keylogger/keylogger.py`

1. **Listener global** — `keyboard.Listener` do `pynput` recebe as teclas pressionadas em qualquer janela.
2. **Teclas normais** — letras, números e símbolos são gravados com `key.char`.
3. **Teclas especiais** — espaço, Enter, Tab, Backspace e Esc viram texto legível (`[BACKSPACE]`, `[ESC]` etc.).
4. **Teclas modificadoras** — Shift, Ctrl, Alt, Cmd e Caps Lock são ignoradas (lista `IGNORAR`).
5. **Gravação** — cada tecla é adicionada ao final de `log.txt`, em UTF-8.

#### `keylogger/keylogger.pyw` — modo furtivo

É o mesmo código do `keylogger.py`, salvo com a extensão `.pyw`. No Windows, essa extensão é
associada ao `pythonw.exe`, que executa o script **sem abrir janela de console** — o usuário não
vê o processo rodando. É por isso que malwares usam `.pyw` (e `.vbs`) para se esconder.

- **Executar:** duplo clique no arquivo ou `pythonw keylogger.pyw`;
- **Encerrar:** não existe `Ctrl+C` sem console. Use o Gerenciador de Tarefas ou o PowerShell
  (`Get-Process pythonw -ErrorAction SilentlyContinue | Stop-Process -Force`).

#### `keylogger/keylogger_email.py` — envio por e-mail

1. **Captura em memória** — as teclas são acumuladas em uma string `log`, sem gravar arquivo.
2. **Agendamento** — `Timer(60, enviar_email)` é reagendado a cada envio.
3. **Envio** — `enviar_email()` monta um `MIMEText` em UTF-8, conecta em `smtp.gmail.com:587`, chama `starttls()`, autentica e envia.
4. **Limpeza** — o `log` é zerado depois que o envio dá certo.
5. **Credenciais** — lidas de `EMAIL_ORIGEM`, `EMAIL_DESTINO` e `EMAIL_SENHA` (variáveis de ambiente); nada de senha no código.

> ⚠️ Use **somente conta de teste** e envie **apenas para você mesmo**.

**Sobre o SMTP:**

- **SMTP** é o protocolo de envio de e-mail. O Gmail usa `smtp.gmail.com` na porta **587** com `STARTTLS` (ou 465 com SSL).
- **Senha de app**: com a verificação em duas etapas ativa, o Gmail não aceita a senha normal em scripts — é preciso gerar uma senha de app de 16 caracteres.
- **`smtplib`** é a biblioteca padrão para enviar e-mail; o pacote `secure-smtplib` (instalado em aula) embrulha o `smtplib` forçando o TLS. O código final usa o `smtplib` padrão com `starttls()` e dispensa o pacote extra.
- **`MIMEText`** monta a mensagem; usar `"plain", "utf-8"` permite acentos no log.
- **`Timer`**: agenda a função `enviar_email` para rodar de novo a cada 60 segundos.
- O provedor de e-mail reage a envios automatizados em sequência com **alertas de segurança** — é um sinal que defesas monitoram.

**Credenciais fora do código:**

```python
import os

EMAIL_ORIGEM = os.environ.get("EMAIL_ORIGEM")
EMAIL_DESTINO = os.environ.get("EMAIL_DESTINO")
SENHA_EMAIL = os.environ.get("EMAIL_SENHA")
```

Senha de app nunca vai para o arquivo: um repositório público expõe também o histórico do Git.
Se uma senha for commitada por engano, **excluir em um novo commit não basta** — ela continua no
histórico. O único conserto real é revogar a senha e gerar outra.

### Como executar

> Execute os comandos **de dentro da pasta `keylogger/`**. Se você veio da parte anterior, use
> `cd ../keylogger`; se está na raiz do projeto, use `cd keylogger`.

#### Captura local — com console (`keylogger.py`)

```bash
python keylogger.py
```

Digite em qualquer janela e abra o `log.txt` gerado na pasta `keylogger/`.
Para encerrar, pressione **Ctrl+C** no terminal.

#### Captura local — furtiva, sem console (`keylogger.pyw`)

Dê duplo clique em `keylogger.pyw` ou execute no terminal, já dentro da pasta `keylogger/`:

```powershell
pythonw keylogger.pyw
```

O script roda sem janela visível e grava no mesmo `log.txt`. Como não há terminal, encerre pelo
**Gerenciador de Tarefas** (procure `Python` e finalize a tarefa) ou pelo PowerShell:

```powershell
Get-Process pythonw -ErrorAction SilentlyContinue | Stop-Process -Force
```

Para conferir se parou:

```powershell
Get-Process pythonw -ErrorAction SilentlyContinue
```

> Se não retornar nada, o processo foi encerrado.

#### Envio por e-mail (`keylogger_email.py`)

1. No Gmail, ative a verificação em duas etapas e gere uma **senha de app**.
2. No terminal, já dentro da pasta `keylogger/`, defina as variáveis e execute:

```powershell
$env:EMAIL_ORIGEM  = "seu.email@gmail.com"
$env:EMAIL_DESTINO = "seu.email@gmail.com"
$env:EMAIL_SENHA   = "abcd efgh ijkl mnop"   # valor fictício — troque pela sua senha de app
python keylogger_email.py
```

- `$env:` vale apenas para aquela janela do terminal;
- se alguma variável faltar, o script avisa e encerra;
- para encerrar o keylogger, use `Ctrl+C`.

### Demonstração

**Código:**

| Captura local (`keylogger.py`) | Envio por e-mail (`keylogger_email.py`) |
|---|---|
| ![Código do keylogger](images/keylogger/01-codigo-local.png) | ![Código do keylogger com envio por e-mail](images/keylogger/04-codigo-email.png) |

**Captura local:**

| Execução do keylogger | Log capturado (`log.txt`) |
|---|---|
| ![Execução do keylogger](images/keylogger/02-execucao-local.png) | ![Log gerado pelo keylogger](images/keylogger/03-log.png) |

**Envio por e-mail:**

| Terminal — envio periódico | Caixa de entrada | E-mail recebido |
|---|---|---|
| ![Terminal do keylogger com envio periódico](images/keylogger/05-terminal-envio.png) | ![E-mails recebidos na caixa de entrada](images/keylogger/06-caixa-de-entrada.png) | ![E-mail recebido com o texto capturado](images/keylogger/07-email-recebido.png) |

> As imagens foram capturadas durante a aula: os prints de código mostram a versão usada em aula e
> a versão final está nas pastas `keylogger/` e `ransomware/`. Na imagem do código com envio por
> e-mail, o e-mail e a senha exibidos são valores fictícios; o script do repositório lê esses dados
> de variáveis de ambiente.

## O que este projeto não faz

Para manter o caráter educacional e seguro, a simulação:

- não se espalha pela rede;
- não cria persistência (não inicia com o sistema);
- não tenta burlar antivírus — o modo `.pyw` apenas oculta a janela de console;
- não envia dados sem configuração explícita — o envio por e-mail só acontece com as variáveis de ambiente definidas e para o destino escolhido;
- não criptografa nada fora da pasta `ransomware/teste_files`;
- não usa dados reais.

## Como se proteger

### Ransomware

- **Backup 3-2-1**: três cópias, em dois tipos de mídia, uma delas offline ou fora da rede.
- **Antivírus/EDR atualizado**, com proteção contra ransomwares.
- **Não abrir anexos ou links suspeitos** — a principal porta de entrada é o phishing.
- **Menor privilégio**: o usuário não deve ter acesso de administrador para tarefas do dia a dia.
- **Atualizações de sistema e aplicativos** em dia.
- **MFA** nas contas importantes.
- **Monitoramento de alterações em massa** em arquivos e compartilhamentos.
- **Segmentação de rede**, para limitar o alcance de uma infecção.
- **Treinamento e conscientização** das pessoas.

### Keylogger

- **EDR/antivírus com detecção comportamental**: um processo desconhecido instalando gancho de teclado (e rodando sem janela, como `pythonw`) é comportamento anômalo.
- **MFA**: o segundo fator não passa pelo teclado do computador.
- **Gerenciador de senhas**: a senha é preenchida automaticamente, não digitada.
- **Allowlisting de aplicativos**: só executa o que está autorizado.
- **Monitorar conexões de saída** e alertas do provedor de e-mail para envios automatizados.
- **Teclado virtual** em bancos e sites sensíveis.
- **Segurança física**: dispositivo USB desconhecido pode ser um keylogger de hardware.

## Aprendizados

- Como a criptografia simétrica funciona na prática com `Fernet`.
- Por que a chave é o ponto crítico de um ransomware.
- Como `os.walk` pode ser usado para percorrer diretórios.
- A importância do backup antes de qualquer operação destrutiva.
- Como detectar o padrão "criptografia em massa + mensagem de resgate" (antivírus e EDR).
- Como um listener global de teclado funciona na prática com `pynput`.
- Como o `.pyw` (`pythonw`) executa um script sem janela de console e por que isso é usado para furtividade.
- Como encerrar um processo que roda sem terminal (Gerenciador de Tarefas / `Stop-Process`).
- Como funciona o envio automatizado por SMTP com `STARTTLS`, `MIMEText` e senha de app.
- Como o provedor de e-mail reage a envios automatizados (alertas de segurança).
- Por que credenciais nunca ficam no código — variáveis de ambiente e `.gitignore`.
- Por que MFA, gerenciador de senhas e EDR reduzem o impacto de um keylogger.

## Autor

**Gabriel Fazio** — [@gabrielffs2](https://github.com/gabrielffs2)

Concluinte do Bootcamp de Cibersegurança do Santander na DIO.

---

Projeto educacional. Não use este código para prejudicar ninguém.
