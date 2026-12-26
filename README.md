<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:101820,50:173B4D,100:4F8F65&height=190&section=header&text=Adan%20William&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Backend%20Java%20%7C%20Spring%20Boot&descAlignY=60" width="100%" alt="Adan William | Backend Java"/>

<p>
  <a href="https://www.linkedin.com/in/awosantos"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://adanwilliamdev.github.io/"><img src="https://img.shields.io/badge/Portfólio-6C63FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfólio"/></a>
  <a href="https://github.com/adanwilliamdev"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
</p>

<img src="https://komarev.com/ghpvc/?username=adanwilliamdev&label=Visitas%20ao%20perfil&color=4F8F65&style=flat-square" alt="Visualizações do perfil"/>

</div>

---

## Sobre mim

Minha trajetória em tecnologia começou na operação: passei mais de **5 anos trabalhando com infraestrutura, redes e NOC (N2/N3) em um provedor de Internet**. Nesse período, acompanhei ambientes de missão crítica, monitoramento 24/7 e serviços que atendiam mais de **12.500 clientes**.

Essa experiência mudou a forma como enxergo software. Em uma operação, não basta algo funcionar no cenário ideal. É preciso entender o que acontece quando há falhas, concorrência, indisponibilidade, dados inconsistentes ou pressão para recuperar um serviço.

Hoje estou direcionando essa bagagem para o **desenvolvimento Backend com Java e Spring Boot**. Tenho estudado e aplicado esses conceitos em projetos próprios, construindo APIs e sistemas que vão além das operações básicas de cadastro.

**O que procuro resolver nos meus projetos:**
- Como impedir que duas operações concorrentes alterem o mesmo recurso de forma incorreta?
- Como garantir que uma requisição repetida não provoque uma cobrança ou transação duplicada?
- Como proteger dados e controlar o acesso aos recursos de uma API?
- Como identificar falhas e manter o sistema compreensível quando algo sai do esperado?

É nesse tipo de problema que concentro meus estudos e minha evolução como desenvolvedor.

<table>
  <tr>
    <td align="center"><strong>5+ anos</strong><br/>Infraestrutura, redes e NOC</td>
    <td align="center"><strong>12.500+</strong><br/>Clientes em ambiente monitorado</td>
    <td align="center"><strong>24/7</strong><br/>Rotina de operação crítica</td>
  </tr>
</table>

---

## Foco técnico

Meu foco principal é Java no desenvolvimento de APIs e serviços Backend. As tecnologias abaixo aparecem nos estudos e projetos publicados no perfil.

**Backend**
<p>
  <img src="https://img.shields.io/badge/Java_17%2F21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java"/>
  <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white" alt="Spring Boot"/>
  <img src="https://img.shields.io/badge/Spring_Security-6DB33F?style=for-the-badge&logo=springsecurity&logoColor=white" alt="Spring Security"/>
  <img src="https://img.shields.io/badge/JPA_%2F_Hibernate-59666C?style=for-the-badge&logo=hibernate&logoColor=white" alt="JPA e Hibernate"/>
  <img src="https://img.shields.io/badge/Maven-C71A36?style=for-the-badge&logo=apachemaven&logoColor=white" alt="Maven"/>
</p>

**Banco de dados e infraestrutura**
<p>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis"/>
  <img src="https://img.shields.io/badge/Flyway-CC0200?style=for-the-badge&logo=flyway&logoColor=white" alt="Flyway"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Linux-333333?style=for-the-badge&logo=linux&logoColor=white" alt="Linux"/>
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
</p>

**Qualidade, testes e documentação**
<p>
  <img src="https://img.shields.io/badge/JUnit_5-25A162?style=for-the-badge&logo=junit5&logoColor=white" alt="JUnit 5"/>
  <img src="https://img.shields.io/badge/Mockito-78A641?style=for-the-badge&logo=java&logoColor=white" alt="Mockito"/>
  <img src="https://img.shields.io/badge/Testcontainers-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Testcontainers"/>
  <img src="https://img.shields.io/badge/OpenAPI-5A8F1F?style=for-the-badge&logo=swagger&logoColor=white" alt="OpenAPI"/>
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" alt="Prometheus"/>
</p>

Também tenho contato com React, TypeScript, Node.js, Python, FastAPI, WebSocket e Vaadin em projetos complementares. **Não são meu foco principal: minha direção profissional é Backend Java.**

---

## Projetos que representam meu foco

Não escolhi estes projetos apenas pela tecnologia usada. Cada um explora problemas específicos de backend, como concorrência, transações, isolamento de dados e disponibilidade.

### 1. [FinPay](https://github.com/adanwilliamdev/finpay)
**Carteira digital e operações financeiras**

Uma carteira digital com ledger transacional. O ponto central do projeto é tratar operações financeiras com consistência, inclusive quando existem solicitações simultâneas ou repetidas.

- Locks otimistas e pessimistas para concorrência.
- Idempotência para evitar processamento duplicado.
- Refresh token rotativo e autenticação.
- Testes de integração com Testcontainers.

`Java 21` `Spring Boot` `PostgreSQL` `Redis` `Flyway` `React` `Docker`

### 2. [Ticketing System](https://github.com/adanwilliamdev/ticketing-system)
**Reserva de ingressos sob concorrência**

Sistema de reservas em que duas pessoas podem tentar adquirir o mesmo ingresso. O desafio é controlar a disputa pelo recurso e impedir reservas inconsistentes.

- Bloqueio pessimista no banco de dados.
- Lock distribuído com Redis.
- Reservas temporárias.
- Pagamentos idempotentes.

`Java 21` `Spring Boot` `PostgreSQL` `Redis` `Flyway` `JUnit 5` `Docker`

### 3. [Baia](https://github.com/adanwilliamdev/baia)
**API SaaS multi-tenant**

Uma API para gestão de projetos e tarefas com separação de dados por organização. O projeto explora como estruturar uma aplicação em que diferentes clientes compartilham a plataforma sem compartilhar seus dados.

- Estratégia de schema por tenant no PostgreSQL.
- Planos com limites por organização.
- Auditoria transacional.
- Testes com Testcontainers.

`Java 21` `Spring Boot` `PostgreSQL` `Flyway` `Testcontainers` `Docker`

### 4. [OrbNOC](https://github.com/adanwilliamdev/OrbNOC)
**Monitoramento de redes inspirado na experiência em NOC**

Este projeto conecta minha experiência anterior em operações de infraestrutura com desenvolvimento de software. A proposta é acompanhar disponibilidade e desempenho de dispositivos e serviços, apresentando informações úteis para diagnóstico.

- Monitoramento ICMP e TCP.
- Tolerância a falhas consecutivas.
- Atualizações em tempo real com WebSocket.
- Alertas, acompanhamento de SLA e wallboard.

`Java 21` `Spring Boot` `PostgreSQL` `Flyway` `WebSocket` `Docker`

### 5. [Burger & Pizza House](https://github.com/adanwilliamdev/Burger-Pizza-House)
**ERP para operação de hamburgueria e pizzaria**

Sistema de gestão que reúne pedidos, receitas, estoque, pagamentos e caixa. O foco está nas regras que conectam essas partes e na consistência das operações.

- Controle de estoque e movimentações auditáveis.
- Integração entre pedidos, receitas e insumos.
- Gestão de pagamentos e caixa.

`Java 21` `Spring Boot` `PostgreSQL` `Redis` `Flyway` `Docker`

### 6. [Geo-Explorer](https://github.com/adanwilliamdev/Geo-Explorer)
**Servidor MCP para trilhas de aprendizagem**

Projeto complementar fora do meu foco principal em Java, voltado à criação de ferramentas para trilhas de aprendizagem.

- Quizzes corrigidos no servidor.
- Certificados assinados e verificáveis.

`TypeScript` `Node.js` `MCP` `Jest` `Docker`

<details>
<summary><strong>Outros projetos</strong></summary>

| Projeto | O que explora | Tecnologias |
|---|---|---|
| [Carranca Bank](https://github.com/adanwilliamdev/carranca-bank) | Internet banking de estudo com PIX, idempotência e auditoria append-only. | Java 17, Spring Boot |
| [Farol](https://github.com/adanwilliamdev/farol) | Monitoramento de sites e APIs, incidentes automáticos e página de status. | Java 21, Vaadin |
| [SVA - Sua Vaga Aqui](https://github.com/adanwilliamdev/sva-platform) | Compatibilidade entre currículo e vaga com TF-IDF e similaridade de cosseno. | Java 21, JDBC |

</details>

---

## GitHub

<div align="center">

<img height="165" src="https://github-stats-extended.vercel.app/api?username=adanwilliamdev&show_icons=true&theme=tokyonight&hide_border=true&locale=pt-br" alt="Estatísticas do GitHub"/>
<img height="165" src="https://github-stats-extended.vercel.app/api/top-langs/?username=adanwilliamdev&layout=compact&theme=tokyonight&hide_border=true&locale=pt-br" alt="Linguagens mais utilizadas"/>

<img src="https://streak-stats.demolab.com?user=adanwilliamdev&theme=tokyonight&hide_border=true&locale=pt_BR" alt="Sequência de contribuições"/>

</div>

---

## Próximos passos

Tenho aprofundado meus estudos em:

- **Backend Java:** arquitetura de APIs, Spring Boot, segurança e testes de integração.
- **Mensageria:** RabbitMQ e Apache Kafka.
- **Cloud e infraestrutura:** AWS, deploy automatizado e Kubernetes.
- **Observabilidade:** métricas, tracing e OpenTelemetry.

---

## Contato

Estou em busca da minha **primeira oportunidade profissional como Desenvolvedor Backend Java Júnior**.

Quero levar para um time de desenvolvimento a experiência que construí em ambientes de operação crítica e continuar evoluindo na construção de APIs e sistemas confiáveis.

<p align="center">
  <a href="https://www.linkedin.com/in/awosantos"><img src="https://img.shields.io/badge/LinkedIn-Vamos_conversar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://adanwilliamdev.github.io/"><img src="https://img.shields.io/badge/Portfólio-Ver_projetos-6C63FF?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfólio"/></a>
</p>

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:101820,50:173B4D,100:4F8F65&height=100&section=footer" width="100%" alt=""/>
</div>
