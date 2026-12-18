# Fundamentos de Cibersegurança Defensiva

Arquivo de conhecimento de apoio para orientar análises consistentes no **DIO Agent**.

## Conceitos Essenciais

- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser explorada (ex.: consulta SQL montada por concatenação de entrada do usuário).
- **Ameaça:** agente, evento ou circunstância com potencial de explorar uma vulnerabilidade (ex.: atacante externo automatizando requisições contra um serviço exposto).
- **Risco:** combinação entre a **probabilidade** de uma ameaça explorar a vulnerabilidade e o **impacto** causado ao ambiente ou negócio caso isso ocorra.

## Tríade CID

- **Confidencialidade:** garantir que dados fiquem acessíveis apenas a quem tem permissão (ex.: vazamento de credenciais fere confidencialidade).
- **Integridade:** garantir que dados e sistemas não sejam alterados de forma indevida (ex.: manipulação de consultas ou registros fere integridade).
- **Disponibilidade:** garantir que sistemas e informações permaneçam acessíveis quando necessários (ex.: negação de serviço ou exclusão de tabelas fere disponibilidade).

## Matriz Simples de Classificação

A severidade final combina impacto e probabilidade considerando o contexto real (não apenas a falha isolada):

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
| :--- | :--- | :--- | :--- | :--- |
| **Alta** | Média | Alta | Crítica | Crítica |
| **Média** | Baixa | Média | Alta | Crítica |
| **Baixa** | Baixa | Baixa | Média | Alta |

## Boas Práticas Defensivas

1. **Consultas parametrizadas (Prepared Statements):** separam comando SQL dos dados informados pelo usuário, evitando SQL Injection.
2. **Armazenamento seguro de senhas:** nunca guardar senhas em texto puro; usar algoritmos de hash específicos para senha (como Argon2 ou bcrypt) com *salt*.
3. **Validação de entrada e codificação de saída:** validar formato, tamanho e tipo no servidor.
4. **Menor privilégio:** contas de aplicação, banco de dados e sistema operacional devem ter apenas as permissões estritamente necessárias.
5. **Superfície mínima de exposição:** fechar portas desnecessárias, aplicar firewall restritivo e manter serviços administrativos fora da internet pública sempre que possível.
6. **Atualização contínua:** manter sistema operacional, runtimes e dependências atualizados.
7. **Logs e monitoramento:** registrar falhas de autenticação e eventos anômalos para detecção rápida, sem registrar segredos ou senhas em log.
8. **Defesa em profundidade:** combinar múltiplas camadas (rede, aplicação, autenticação, banco de dados e backup) em vez de depender de uma única barreira.

## Sobre Referências Técnicas (MITRE ATT&CK / CWE)

- Use **MITRE ATT&CK** para situar o comportamento em táticas e técnicas de ataque (por exemplo, a exploração de aplicações voltadas para a internet como vetor de acesso inicial).
- Use **CWE** para classificar a classe da fraqueza de software (por exemplo, injeção de SQL).
- Só cite identificadores numéricos quando confirmados; na dúvida, descreva a classe da técnica sem chutar o código.
