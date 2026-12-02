# 11. Interfaces de monitoramento

## 11.1 Console desktop

Cliente que se conecta ao backup server (instalado no próprio servidor Windows ou em qualquer máquina Windows quando o servidor é o appliance Linux). Suporta login com usuário e senha, SSO (SAML) e MFA, mantém a sessão por 5 minutos em caso de queda, precisa ser da mesma versão do servidor e se atualiza automaticamente.

Regiões da janela:

- Menu principal: credenciais, papéis, detecção de malware, exclusões globais, tráfego de rede, banco de configuração, licença, tema e exportação de logs.
- Ribbon: aba Home fixa e abas contextuais (por exemplo, aba Job com Start, Stop, Retry, Active Full, Statistics, Report).
- Painel de navegação: árvore da view ativa e botões de troca de view.
- Área de trabalho: lista com colunas ordenáveis e configuráveis.

Views relevantes:

- Home: nós Jobs, Last 24 Hours (Running, Success, Warning, Failed), Backups e Replicas; filtros personalizados de jobs.
- History: histórico de todas as sessões.
- Inventory: infraestrutura virtual e nó Malware Detection.
- Backup Infrastructure: componentes do Veeam com ícones de estado.
- Analytics (com Veeam ONE): Threat Center, Backup Overview, Backup Heatmap e Jobs Calendar.

Na janela de detalhes do job, a linha de ocupação (por exemplo, "Busy: Source 99% > Proxy 12% > Network 5% > Target 3%") e a linha "Primary bottleneck" mostram o componente limitante. Linhas amarelas indicam avisos e vermelhas, erros. O assistente Veeam Intelligence responde perguntas, com limite de 200 por dia por licença e sem uso de informações confidenciais.

## 11.2 Interface web (novidade da versão 13)

Acessível pelo navegador, indisponível na Community Edition e restrita, por enquanto, ao papel Veeam Backup Administrator.

- Barra superior: horário do servidor, usuário, notificações, configurações (limites de disco, SNMP e Syslog, credenciais, atualizações, Veeam Intelligence, aparência) e About (coleta de logs e Swagger da API REST).
- Running Sessions: sessões de Instant Recovery ativas.
- Home: painel Overview (Resiliency Overview, Infrastructure Health, Protection Overview, Threat Hunting, Protected Workloads, Top Repositories), painel Jobs e painel Backups.
- Infrastructure: repositórios, proxies e servidores gerenciados.
- Audit: logs e rastreamento das ações dos usuários.
- Analytics: painéis e relatórios do Veeam ONE.

A interface web é ideal para visão geral e acesso remoto; o console continua sendo a ferramenta de diagnóstico detalhado.

---

[← 10. Monitoramento da execução do backup](10-monitoramento-da-execucao-do-backup.md) · [Índice](../README.md) · [12. Recuperação de máquinas virtuais (VMware e Hyper-V) →](12-recuperacao-de-maquinas-virtuais-vmware-e-hyper-v.md)
