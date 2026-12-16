# Simulação de Malware em Python — Projeto Educacional

> ⚠️ **Aviso:** este projeto é uma **simulação para fins de estudo**. Ele deve ser executado
> **somente em ambiente isolado** (máquina virtual ou laboratório próprio), com **dados fictícios**.
> Nunca execute em máquinas de terceiros, redes corporativas ou com arquivos reais.

## 📌 Sobre o projeto

Este projeto foi desenvolvido como parte do desafio **"Simulando um Malware de Captura de Dados
Simples em Python e Aprendendo a se Proteger"** da [DIO](https://dio.me).

O objetivo é entender **como um malware funciona por dentro** — criptografia de arquivos no
ransomware e captura de teclas no keylogger — para depois compreender **como se proteger**.

O projeto tem duas partes:

| Parte | Script(s) | O que faz |
|---|---|---|
| **Ransomware** | `ransomware.py` + `descriptografar.py` | criptografa os arquivos de `teste_files` e permite restaurá-los |
| **Keylogger** | `keylogger.py` | registra as teclas digitadas em `log.txt` (captura local) |
| **Keylogger (e-mail)** | `keylogger_email.py` | envia o log capturado por e-mail em intervalos regulares (requer variáveis de ambiente) |

A simulação atua apenas sobre a pasta `teste_files` e sobre um arquivo de log local, com dados
fictícios criados para o estudo.

> A variante com **envio por e-mail** (`keylogger_email.py`) também está no repositório,
> mas **sem credenciais**: o e-mail e a senha de app são lidos de variáveis de ambiente.

## ⚙️ Como funciona

O projeto tem quatro scripts.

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

### `keylogger.py`

1. **Listener global** — `keyboard.Listener` do `pynput` recebe as teclas pressionadas em qualquer janela.
2. **Teclas normais** — letras, números e símbolos são gravados com `key.char`.
3. **Teclas especiais** — espaço, Enter, Tab, Backspace e Esc viram texto legível (`[BACKSPACE]`, `[ESC]` etc.).
4. **Teclas modificadoras** — Shift, Ctrl, Alt, Cmd e Caps Lock são ignoradas (lista `IGNORAR`).
5. **Gravação** — cada tecla é adicionada ao final de `log.txt`, em UTF-8.

### `keylogger_email.py`

1. **Captura em memória** — as teclas são acumuladas em uma string `log`, sem gravar arquivo.
2. **Agendamento** — `Timer(60, enviar_email)` é reagendado a cada envio.
3. **Envio** — `enviar_email()` monta um `MIMEText` em UTF-8, conecta em `smtp.gmail.com:587`, chama `starttls()`, autentica e envia.
4. **Limpeza** — o `log` só é zerado depois que o envio dá certo.
5. **Credenciais** — lidas de `EMAIL_ORIGEM`, `EMAIL_DESTINO` e `EMAIL_SENHA` (variáveis de ambiente); nada de senha no código.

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
├── keylogger.py           # captura local de teclas
├── keylogger_email.py     # captura + envio por e-mail (credenciais via ambiente)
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
- `log.txt` — teclas capturadas pelo keylogger

## ✅ Requisitos

- Python 3.8 ou superior
- Bibliotecas `cryptography` e `pynput` (listadas em [`requirements.txt`](./requirements.txt))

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

4. Execute o keylogger:

```bash
python keylogger.py
```

Digite em qualquer janela e abra o `log.txt` gerado na pasta do projeto.
Para encerrar, pressione **Ctrl+C** no terminal.

> O keylogger também pode ser renomeado para `.pyw` e executado com `pythonw`, rodando **sem
> janela de console**. Nesse caso não há Ctrl+C: encerre pelo Gerenciador de Tarefas ou com
> `Get-Process pythonw | Stop-Process -Force`.

5. Execute o keylogger com envio por e-mail (opcional):

```powershell
$env:EMAIL_ORIGEM  = "seu.email@gmail.com"
$env:EMAIL_DESTINO = "seu.email@gmail.com"
$env:EMAIL_SENHA   = "abcd efgh ijkl mnop"   # valor fictício — troque pela sua senha de app
python keylogger_email.py
```

> Use somente conta de teste e envio para você mesmo. As variáveis `$env:` valem apenas para
> aquela janela do terminal.

## 🖼️ Demonstração

### Código

| Criptografia (`ransomware.py`) | Restauração (`descriptografar.py`) |
|---|---|
| ![Script de criptografia](images/01-ransomware-py.png) | ![Script de restauração](images/02-descriptografar-py.png) |

### Execução

![Execução do ransomware e restauração dos arquivos](images/03-demonstracao.png)

## 📧 Keylogger com envio por e-mail

`keylogger_email.py` é a variante que envia o log por e-mail a cada 60 segundos.

> ⚠️ Use **somente conta de teste** e envie **apenas para você mesmo**. O arquivo não contém
> credenciais: elas vêm de variáveis de ambiente.

### Configuração

1. No Gmail, ative a verificação em duas etapas e gere uma **senha de app**.
2. No terminal, defina as variáveis e execute:

```powershell
$env:EMAIL_ORIGEM  = "seu.email@gmail.com"
$env:EMAIL_DESTINO = "seu.email@gmail.com"
$env:EMAIL_SENHA   = "abcd efgh ijkl mnop"   # valor fictício — troque pela sua senha de app
python keylogger_email.py
```

- `$env:` vale apenas para aquela janela do terminal;
- se alguma variável faltar, o script avisa e encerra;
- para encerrar o keylogger, use `Ctrl+C`.

### Como funciona

1. As teclas são acumuladas em uma string `log` na memória, sem gravar arquivo.
2. Um `Timer(60, enviar_email)` agenda o envio periódico.
3. `enviar_email()` monta um `MIMEText` em UTF-8, conecta em `smtp.gmail.com:587`, chama `starttls()`, autentica e envia.
4. Depois do envio, o `log` é zerado.

### Credenciais fora do código

```python
import os

EMAIL_ORIGEM = os.environ.get("EMAIL_ORIGEM")
EMAIL_DESTINO = os.environ.get("EMAIL_DESTINO")
SENHA_EMAIL = os.environ.get("EMAIL_SENHA")
```

Senha de app nunca vai para o arquivo: um repositório público expõe também o histórico do Git.
Se uma senha for commitada por engano, **excluir em um novo commit não basta** — ela continua no
histórico. O único conserto real é revogar a senha e gerar outra.

### Pontos de atenção encontrados no laboratório

- **`Timer` fora do `if log:`** — se o reagendamento ficar dentro do `if`, o primeiro ciclo com log vazio encerra a cadeia e o envio nunca mais acontece.
- **`timeout` no `SMTP`** — sem ele, uma porta bloqueada trava o script indefinidamente, sem mensagem de erro.
- **UTF-8 no `MIMEText`** — texto com acento gera `UnicodeEncodeError` no charset padrão.
- **Limpar o `log` só depois do envio** — se a limpeza ficar no `except`, o conteúdo capturado é perdido quando o envio falha.

## 🚫 O que este projeto **não** faz

Para manter o caráter educacional e seguro, a simulação:

- não se espalha pela rede;
- não cria persistência (não inicia com o sistema);
- não se oculta de antivírus;
- não envia dados sem configuração explícita — o envio por e-mail só acontece com as variáveis de ambiente definidas e para o destino escolhido;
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

## 🛡️ Como se proteger de um keylogger

- **EDR/antivírus com detecção comportamental**: um processo desconhecido instalando gancho de teclado (e rodando sem janela, como `pythonw`) é comportamento anômalo.
- **MFA**: o segundo fator não passa pelo teclado do computador.
- **Gerenciador de senhas**: a senha é preenchida automaticamente, não digitada.
- **Allowlisting de aplicativos**: só executa o que está autorizado.
- **Monitorar conexões de saída** e alertas do provedor de e-mail para envios automatizados.
- **Teclado virtual** em bancos e sites sensíveis.
- **Segurança física**: dispositivo USB desconhecido pode ser um keylogger de hardware.

## 🧠 Aprendizados

- Como a criptografia simétrica funciona na prática com `Fernet`.
- Por que a chave é o ponto crítico de um ransomware.
- Como `os.walk` pode ser usado para percorrer diretórios.
- A importância do backup antes de qualquer operação destrutiva.
- Como detectar o padrão "criptografia em massa + mensagem de resgate" (antivírus e EDR).
- Como um listener global de teclado funciona na prática com `pynput`.
- Como funciona o envio automatizado por SMTP e como o provedor de e-mail reage a ele.
- Por que MFA, gerenciador de senhas e EDR reduzem o impacto de um keylogger.

## 🔜 Próximos passos

- Adicionar **testes automatizados** para o ciclo de criptografia e restauração.

## 👤 Autor

**Gabriel Fazio** — [@gabrielffs2](https://github.com/gabrielffs2)

Estudante de cibersegurança na DIO.

---

Projeto educacional. Não use este código para prejudicar ninguém.
