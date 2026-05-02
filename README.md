#  Projeto Prático: Simulação de Ameaças e Defesa Cibernética

> ** AVISO DE ÉTICA E RESPONSABILIDADE:**
> Este projeto foi desenvolvido estritamente para fins **EDUCACIONAIS**. O objetivo é entender a mecânica de funcionamento de malwares para fortalecer estratégias de defesa. O uso dessas técnicas sem autorização em sistemas de terceiros é ilegal e antiético. Todo o desenvolvimento foi realizado em ambiente controlado.

---

##  Sobre o Desafio
Este projeto faz parte de um estudo prático sobre cibersegurança da Bootcamp Riachuelo com a Dio, onde foram implementados scripts em Python para simular comportamentos anômalos comuns em ataques reais.

### Tecnologias Utilizadas
*   **Linguagem:** Python 3.12+
*   **OS:** Linux Mint
*   **Bibliotecas:** `cryptography` (Fernet), `pynput`
*   **Editor:** Vim

---

##  Implementações Realizadas

### 1. Ransomware Simulado
O script realiza a criptografia simétrica de arquivos dentro de um diretório alvo (`arquivos_vagas`).
*   **Como funciona:** Gera uma chave única, lê os arquivos do diretório e sobrescreve o conteúdo original com dados cifrados.
*   **Foco Defensivo:** Entender a importância de backups offline e monitoramento de alterações em massa no sistema de arquivos.

### 2. Keylogger Simulado
Captura eventos de teclado e os armazena em um arquivo de log local.
*   **Como funciona:** Utiliza um `Listener` para monitorar interrupções do teclado e salva o timestamp de cada tecla pressionada.
*   **Foco Defensivo:** Demonstra a necessidade de softwares de proteção de endpoint (EDR) que monitorem injeções de scripts e acesso a APIs do sistema.

---

##  Reflexão e Defesa
A principal lição deste desafio é que a segurança deve ser feita em camadas:
*   **Prevenção:** Treinamento de usuários e controle rígido de permissões (Princípio do Menor Privilégio).
*   **Detecção:** Implementação de ferramentas que identifiquem processos tentando criptografar arquivos rapidamente.
*   **Resposta:** Ter um plano de recuperação de desastres e backups íntegros.

---

##  Como rodar o laboratório
1. Ative o ambiente virtual: `source env/bin/activate`
2. Para o Ransomware: `python3 ransomware.py`
3. Para o Keylogger: `python3 keylogger.py

[     

https://github.com/user-attachments/assets/e057c64c-4064-4d26-b4d6-9298d8b52b37

]
