# Adan William

### Backend Java Developer | Spring Boot | PostgreSQL

**Desenvolvedor Backend Java Júnior** · Disponível para oportunidades

Passei mais de 5 anos trabalhando com infraestrutura crítica e operações NOC (N2/N3) em provedores de Internet. Hoje, aplico essa experiência na construção de APIs REST e sistemas backend com Java, Spring Boot, PostgreSQL e Docker.

Meu foco está em desenvolver soluções que vão além do CRUD: regras de negócio, segurança, controle de concorrência, integridade de dados, testes automatizados e observabilidade.

---

## Sobre mim

- 5+ anos de experiência em infraestrutura, redes e operações NOC.
- 12.500+ clientes em ambientes monitorados.
- 14 projetos públicos no GitHub.
- Experiência com ambientes críticos e monitoramento 24/7.
- Foco em desenvolvimento Backend com Java e Spring Boot.

[GitHub](https://github.com/adanwilliamdev) · [LinkedIn](https://www.linkedin.com/in/awosantos) · [Portfólio](https://adanwilliamdev.github.io/)

---

## Tech Stack

**Backend**

![Java](https://img.shields.io/badge/Java_17%2F21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Security](https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![Spring Data JPA](https://img.shields.io/badge/Spring_Data_JPA-6DB33F?style=flat-square&logo=spring&logoColor=white)
![Hibernate](https://img.shields.io/badge/Hibernate-59666C?style=flat-square&logo=hibernate&logoColor=white)
![Maven](https://img.shields.io/badge/Maven-C71A36?style=flat-square&logo=apachemaven&logoColor=white)

**Database & Infrastructure**

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Flyway](https://img.shields.io/badge/Flyway-CC0200?style=flat-square&logo=flyway&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

**Testing & Documentation**

![JUnit 5](https://img.shields.io/badge/JUnit_5-25A162?style=flat-square&logo=junit5&logoColor=white)
![Mockito](https://img.shields.io/badge/Mockito-78A641?style=flat-square&logo=mockito&logoColor=white)
![Testcontainers](https://img.shields.io/badge/Testcontainers-2496ED?style=flat-square&logo=docker&logoColor=white)
![JaCoCo](https://img.shields.io/badge/JaCoCo-ED8B00?style=flat-square&logoColor=white)
![Swagger](https://img.shields.io/badge/OpenAPI-85EA2D?style=flat-square&logo=swagger&logoColor=black)

**Experiência complementar**

Python · FastAPI · Node.js · Express · Prisma · TypeScript · Spring Cloud · Spring AI · WebSocket/STOMP

---

## Projetos em destaque

Projetos desenvolvidos para explorar problemas reais de engenharia de software, com atenção especial à consistência de dados, segurança, concorrência e qualidade de código.

### 01. AWOS Bank

[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github)](https://github.com/adanwilliamdev/awosbank)

Internet Banking com dashboard financeiro, extrato com filtros e gerenciamento de chaves PIX.

- Auditoria append-only com triggers PostgreSQL, bloqueando alterações e registrando tentativas de modificação.
- Testes de concorrência em transferências financeiras.
- Testcontainers com PostgreSQL real.
- Cobertura de testes com JaCoCo.
- Pipeline CI/CD com GitHub Actions e publicação de imagens no GHCR.

`Java 17` `Spring Boot` `Spring Security` `PostgreSQL` `Flyway` `Testcontainers` `Docker`

### 02. Torque Gestão

[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github)](https://github.com/adanwilliamdev/Torque_Gestao)

Sistema de gestão de oficinas mecânicas com clientes, veículos, orçamentos, ordens de serviço e controle de estoque.

- Fluxo de estados controlado para ordens de serviço.
- Perfis de acesso: administrador, gerente, recepção e mecânico.
- Controle de concorrência otimista no estoque.
- JWT com refresh token rotativo e proteção CSRF.
- Testes de integração com Testcontainers.

`Java 21` `Spring Boot` `Spring Security` `PostgreSQL` `Flyway` `Testcontainers` `Docker`

### 03. Ticketing System

[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github)](https://github.com/adanwilliamdev/ticketing-system)

Sistema de reservas e pagamentos inspirado em plataformas de venda de ingressos, com foco em alta concorrência.

- Lock pessimista no banco de dados.
- Lock distribuído com Redisson e Redis.
- Reservas temporárias com expiração automática.
- Idempotência no processamento de pagamentos.
- Testes de expiração, concorrência, idempotência e falhas de gateway.

`Java 21` `Spring Boot` `PostgreSQL` `Redis` `Flyway` `JUnit 5` `Mockito` `Docker`

### 04. OrbNOC

[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github)](https://github.com/adanwilliamdev/OrbNOC)

Plataforma de monitoramento de redes em tempo real, inspirada na minha experiência profissional em operações NOC.

- Monitoramento ICMP e TCP com tolerância a falhas consecutivas.
- Atualizações em tempo real via WebSocket.
- Painel operacional, mapa de dispositivos e wallboard NOC.
- Alertas de indisponibilidade, recuperação e SLA.
- Relatórios de SLA em CSV e Excel.
- Diagnósticos com ping, traceroute, DNS e verificação de portas.
- Autenticação Argon2, JWT em cookie httpOnly e proteção CSRF.

`Java 21` `Spring Boot` `PostgreSQL` `Flyway` `WebSocket` `Apache POI` `Docker`

---

## Outros projetos

| Projeto | Descrição | Tecnologias |
|---|---|---|
| [TaskFlow](https://github.com/adanwilliamdev/task-management) | Arquitetura de microsserviços com API Gateway, Eureka, autenticação, usuários, tarefas e notificações. | Java, Spring Cloud, Eureka |
| [Itaú Java AI Order System](https://github.com/adanwilliamdev/itau-java-ai-order-system) | Sistema de pedidos com State, Strategy, Observer, Chain of Responsibility e comandos de voz. | Java, Spring AI |
| [Burger & Pizza House ERP](https://github.com/adanwilliamdev/Burger-Pizza-House) | ERP para restaurantes com pedidos transacionais e controle automático de estoque. | Node.js, Express, Prisma |
| [Study Planner](https://github.com/adanwilliamdev/study-planner) | Gerenciador de estudos com cronograma, Pomodoro, notificações em tempo real e JWT. | Spring Boot, WebSocket |

---

## Inteligência Artificial & MCP

| Projeto | Descrição | Tecnologias |
|---|---|---|
| [Geo-Explorer](https://github.com/adanwilliamdev/Geo-Explorer) | Servidor MCP com ferramentas para trilhas de aprendizagem, desafios e certificados. | TypeScript, MCP |
| [LivroCerto](https://github.com/adanwilliamdev/assistente-virtual-ia) | Assistente de recomendação de livros fundamentado em uma base de conhecimento própria. | IA, RAG |
| [EstudoAtivo-NotebookLM](https://github.com/adanwilliamdev/EstudoAtivo-NotebookLM) | Estudo de finanças pessoais com IA, fontes curadas e engenharia de prompts. | IA, Prompt Engineering |

---

## Atualmente estudando e desenvolvendo

- **Backend Java:** aprofundamento em Spring Boot, arquitetura e boas práticas.
- **Segurança:** autenticação, autorização, JWT e proteção de APIs.
- **Mensageria:** estudos com RabbitMQ e Apache Kafka.
- **Qualidade:** testes automatizados, integração e cobertura de código.
- **DevOps:** Docker, CI/CD e automação de pipelines.

Busco minha primeira oportunidade profissional como Desenvolvedor Backend Java Júnior, em um time onde possa contribuir com minha experiência em tecnologia, evoluir tecnicamente e participar da construção de sistemas reais.

---

## Contato

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/awosantos)
[![GitHub](https://img.shields.io/badge/GitHub-Seguir-181717?style=flat-square&logo=github)](https://github.com/adanwilliamdev)
[![Portfolio](https://img.shields.io/badge/Portfolio-Acessar-6C63FF?style=flat-square&logo=googlechrome&logoColor=white)](https://adanwilliamdev.github.io/)

**Disponível para oportunidades como Desenvolvedor Backend Java Júnior.**
