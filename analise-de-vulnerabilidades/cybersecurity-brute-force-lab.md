# Estudo de Ataques de Força Bruta com Kali Linux e Medusa

## Sobre o projeto

Este projeto tem como objetivo documentar os conhecimentos adquiridos durante o curso de cibersegurança, principalmente sobre ataques de força bruta, exploração de credenciais fracas e métodos de prevenção.

A proposta é entender como diferentes serviços podem apresentar vulnerabilidades relacionadas à autenticação e como podemos melhorar a segurança desses sistemas.

Para este desafio, optei por uma abordagem documental, explicando a configuração do ambiente, os procedimentos de uma simulação e as possíveis medidas de segurança.

## Ferramentas utilizadas no estudo

- Kali Linux — Sistema operacional voltado para testes de segurança.
- Medusa — Ferramenta de auditoria de credenciais.
- Metasploitable 2 — Sistema desenvolvido propositalmente com vulnerabilidades.
- DVWA — Aplicação web vulnerável utilizada para estudos.
- VirtualBox — Software para criação de máquinas virtuais.
- GitHub — Plataforma para documentação do projeto.

## 1. Configuração do ambiente

Para realizar esse tipo de teste de forma segura, podemos utilizar duas máquinas virtuais dentro do VirtualBox.

| Máquina | Função | IP de exemplo |
|---|---|---|
| Kali Linux | Máquina de auditoria | 192.168.56.101 |
| Metasploitable 2 | Máquina vulnerável | 192.168.56.102 |

As duas máquinas devem estar configuradas em uma rede Host-Only, evitando que os serviços vulneráveis fiquem expostos diretamente à internet.

A estrutura do ambiente seria a seguinte:

```text
VirtualBox
    |
    |-- Rede Host-Only
          |
          |-- Kali Linux
          |-- Metasploitable 2
                |-- FTP
                |-- SMB
                |-- DVWA
```

Alguns comandos básicos para verificar a configuração da rede e consultar a ferramenta são:

```bash
ip addr
ping -c 4 192.168.56.102
medusa -h
medusa -d
```

Os endereços IP apresentados são apenas exemplos e podem variar dependendo da configuração das máquinas virtuais.

## 2. O que é um ataque de força bruta?

Um ataque de força bruta consiste em realizar várias tentativas de autenticação com o objetivo de descobrir uma credencial válida.

Esse tipo de ataque pode explorar principalmente sistemas que possuem senhas fracas, credenciais padrões ou que não apresentam limites de tentativas de login.

Existem algumas variações dessa técnica:

- Brute Force: realiza várias tentativas de combinações.
- Dictionary Attack: utiliza uma lista de possíveis senhas.
- Password Spraying: utiliza uma mesma senha em diferentes contas.
- Credential Stuffing: utiliza credenciais obtidas anteriormente em outros sistemas.

## 3. Wordlists

Uma wordlist é basicamente um arquivo de texto contendo possíveis valores que podem ser utilizados durante uma auditoria.

Para representar esse conceito, podemos utilizar contas e senhas fictícias de um laboratório.

Exemplo de usuários:

```text
usuario_teste01
usuario_teste02
usuario_teste03
```

Exemplo de senhas fictícias:

```text
SenhaLaboratorio01
SenhaLaboratorio02
SenhaLaboratorio03
```

Essas listas demonstram como os dados podem ser organizados em arquivos de texto, com um elemento por linha.

Em um ambiente real, não devemos armazenar ou compartilhar credenciais legítimas em repositórios públicos.

## 4. Cenário 01 — Serviço FTP

O FTP (File Transfer Protocol) é um protocolo utilizado para transferência de arquivos entre computadores.

Um dos problemas do FTP tradicional é que ele não possui criptografia nativa para proteger as informações transmitidas.

Em uma simulação de auditoria, o Medusa pode ser utilizado para avaliar a resistência da autenticação desse serviço.

### Procedimento proposto

1. Verificar a comunicação entre as máquinas virtuais.
2. Identificar se o serviço FTP está disponível.
3. Preparar contas fictícias para o laboratório.
4. Avaliar o comportamento do serviço diante de tentativas de autenticação.
5. Verificar os registros de acesso e possíveis falhas.

### Possíveis impactos

- Acesso não autorizado a arquivos.
- Exposição de informações.
- Alteração ou exclusão de arquivos.
- Comprometimento de credenciais.

### Medidas de prevenção

- Substituir FTP por SFTP.
- Utilizar senhas fortes e únicas.
- Restringir o acesso ao serviço.
- Monitorar tentativas de autenticação.
- Desativar serviços que não estão sendo utilizados.

## 5. Cenário 02 — Formulário Web (DVWA)

O DVWA é uma aplicação web criada especificamente para o aprendizado de segurança.

Nesse cenário, o objetivo é entender como formulários de login podem ser vulneráveis quando não possuem mecanismos adequados de proteção contra tentativas repetitivas.

### Procedimento proposto

1. Acessar o DVWA dentro do ambiente virtual.
2. Identificar o funcionamento do formulário de autenticação.
3. Observar as diferenças entre respostas de sucesso e falha.
4. Analisar o comportamento do sistema diante de múltiplas tentativas.
5. Verificar a existência de mecanismos de proteção.

Um ponto importante é que apenas receber uma resposta HTTP 200 não significa necessariamente que o login foi realizado com sucesso. É necessário analisar o conteúdo da resposta e o estado da autenticação.

### Possíveis impactos

- Comprometimento de contas.
- Acesso a informações privadas.
- Utilização indevida de permissões.
- Exposição de dados pessoais.

### Medidas de prevenção

- Implementar autenticação multifator (MFA).
- Limitar tentativas de login.
- Utilizar CAPTCHA quando necessário.
- Aplicar bloqueios temporários.
- Armazenar senhas utilizando algoritmos como Argon2id ou bcrypt.
- Monitorar atividades suspeitas.

## 6. Cenário 03 — Password Spraying em SMB

O SMB (Server Message Block) é um protocolo utilizado principalmente para compartilhamento de arquivos e recursos em uma rede.

Diferentemente da força bruta tradicional, o Password Spraying consiste em testar uma mesma senha em diferentes contas.

Essa técnica explora principalmente situações em que vários usuários utilizam senhas semelhantes ou padrões de senha definidos pela organização.

### Enumeração de usuários

A enumeração consiste na identificação de informações sobre contas existentes em determinado sistema.

Quando um serviço permite a exposição desnecessária dessas informações, ele pode facilitar outras etapas de um ataque.

### Procedimento proposto

1. Identificar a disponibilidade do serviço SMB.
2. Analisar quais informações sobre usuários estão expostas.
3. Utilizar contas fictícias previamente definidas no laboratório.
4. Avaliar os mecanismos de proteção da autenticação.
5. Verificar os registros de segurança.

### Possíveis impactos

- Acesso indevido a pastas compartilhadas.
- Exposição de documentos internos.
- Comprometimento de contas.
- Movimentação lateral dentro de uma rede.

### Medidas de prevenção

- Desativar o SMBv1.
- Restringir a exposição de informações sobre usuários.
- Aplicar políticas de senhas fortes.
- Monitorar falhas de autenticação em múltiplas contas.
- Restringir permissões de compartilhamento.
- Manter os sistemas atualizados.

## 7. Comparação entre os cenários

| Serviço | Técnica estudada | Principal risco | Prevenção |
|---|---|---|---|
| FTP | Força bruta | Acesso indevido a arquivos | SFTP e controle de acesso |
| DVWA | Tentativas automatizadas | Comprometimento de contas | MFA e limite de tentativas |
| SMB | Password Spraying | Comprometimento da rede | Monitoramento e políticas de senha |

## 8. Validação e resultados esperados

Para validar os cenários em uma futura execução prática, seria necessário verificar:

- Se as máquinas virtuais conseguem se comunicar.
- Se os serviços estão disponíveis.
- Se as tentativas de autenticação são registradas.
- Se existem mecanismos de bloqueio.
- Se as medidas de proteção conseguem reduzir os riscos apresentados.

Este projeto possui caráter documental. Portanto, os resultados apresentados são esperados com base nos conceitos estudados, e não representam acessos efetivamente realizados ou vulnerabilidades confirmadas por testes próprios.

## 9. Conhecimentos adquiridos

Durante o estudo deste conteúdo, foi possível compreender melhor como funciona a autenticação em diferentes serviços e como uma senha fraca pode comprometer a segurança de um sistema.

Também foi possível entender que a força bruta não depende necessariamente de uma vulnerabilidade no código da aplicação. Em alguns casos, o problema está diretamente relacionado à configuração do serviço ou à falta de mecanismos de proteção.

Outro ponto importante foi compreender a diferença entre força bruta tradicional e Password Spraying, além da importância do monitoramento de logs para identificar comportamentos suspeitos.

## 10. Conclusão

Com este projeto, consegui organizar os principais conceitos estudados sobre ataques de força bruta e segurança de credenciais.

O que mais chama atenção nesse tipo de ataque é que medidas relativamente simples, como utilizar senhas fortes, limitar tentativas de autenticação e monitorar acessos, já conseguem reduzir consideravelmente os riscos.

Além de conhecer as ferramentas utilizadas em auditorias de segurança, considero importante entender como prevenir esses ataques e proteger os sistemas.