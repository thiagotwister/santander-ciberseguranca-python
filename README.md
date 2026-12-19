# Simulação de Ransomware e Keylogger com Python

> **⚠️ Aviso:** Projeto desenvolvido exclusivamente para fins educacionais em ambiente controlado, como parte do bootcamp *Santander - Cibersegurança do Zero à Prática* (DIO).

## 📌 Objetivo

Compreender na prática como ameaças reais — especificamente *ransomware* e *keylogger* — operam por baixo dos panos usando Python. Ao simular o fluxo de criptografia de arquivos e a captura silenciosa de teclas, o objetivo foi entender a lógica do ataque para saber exatamente como identificar, prevenir e mitigar esses riscos.

## 📁 Estrutura do Repositório

```text
santander-ciberseguranca-python/
├── README.md
├── keylogger/
│   ├── keylogger.pyw
│   └── keylogger_email.py
└── ransomware/
    ├── ransomware.py
    └── descriptografar.py
```

## 🧪 Experimentos Realizados

### 1. Ransomware Simulado (`ransomware/`)
- **`ransomware.py`:** Gera uma chave criptográfica simétrica utilizando a biblioteca `cryptography` (padrão Fernet), percorre os arquivos de teste dentro do diretório `test_files/`, substitui o conteúdo original pela versão criptografada e cria o arquivo `LEIA_ISSO.txt` com a nota simulada de resgate.
- **`descriptografar.py`:** Carrega a chave previamente gerada e salva, percorre novamente os arquivos em `test_files/` e reverte a criptografia para restaurar os dados originais. O script também inclui tratamento de erros para lidar com arquivos ausentes ou falhas de decodificação caso a chave esteja incorreta.
- **O que observei no teste:** Antes da execução, os arquivos de texto em `test_files/` eram perfeitamente legíveis. Após rodar `ransomware.py`, todo o conteúdo tornou-se ilegível (cifrado) e a nota `LEIA_ISSO.txt` surgiu na pasta. Ao executar `descriptografar.py` com a chave correta, os arquivos voltaram integralmente ao estado original.

### 2. Keylogger Simulado (`keylogger/`)
- **`keylogger.pyw`:** Utiliza uma biblioteca de monitoramento de eventos de teclado (`pynput`) para capturar cada tecla pressionada e gravar os registros no arquivo `log.txt`. A extensão `.pyw` é usada no Windows para executar o script em segundo plano, sem abrir a janela do terminal/prompt de comando.
- **`keylogger_email.py`:** Estende a funcionalidade básica configurando o envio periódico do conteúdo capturado por e-mail através do protocolo SMTP. Todos os dados de e-mail e senha presentes no repositório são fictícios, mantidos apenas para fins de demonstração do código.
- **O que observei no teste:** Durante o teste controlado, toda digitação feita no sistema (incluindo teclas especiais e espaços) foi registrada de forma contínua e discreta no arquivo de log, evidenciando o risco de exposição de credenciais e dados sensíveis caso o usuário execute um script desconhecido.

## 🛡️ Reflexão sobre Defesa e Prevenção

- **Antivírus / EDR:** Soluções modernas vão além da assinatura de arquivos e monitoram o comportamento em tempo real — detectando e bloqueando processos que tentam criptografar dezenas de arquivos rapidamente ou capturar teclas em segundo plano.
- **Firewall:** Atua controlando tanto o tráfego de entrada quanto o de saída, impedindo que um malware como o keylogger envie os dados coletados para servidores externos não autorizados (exfiltração via SMTP, por exemplo).
- **Sandboxing:** Permite executar arquivos suspeitos ou desconhecidos em um ambiente isolado e descartável, revelando comportamentos maliciosos sem comprometer o sistema operacional real ou os dados do usuário.
- **Backups isolados e Conscientização:** Manter backups regulares offline (ou imutáveis) garante a recuperação dos dados sem ceder a pedidos de resgate. Paralelamente, a atenção constante a e-mails e anexos suspeitos (*phishing*) é a primeira e principal barreira para evitar que o código chegue a ser executado.

## 📚 Autor

**Thiago Silva**
