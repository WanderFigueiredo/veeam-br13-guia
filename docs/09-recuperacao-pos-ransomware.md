# 9. Recuperação pós-ransomware

Premissa: o objetivo não é restaurar rápido, e sim restaurar limpo. Recolocar no ar uma VM infectada ou um AD comprometido reinicia o ataque.

## 9.1 Fase 1: contenção

- Isolar a rede afetada sem desligar servidores indiscriminadamente (preservar evidências).
- Isolar o backup server e os repositórios; não fazer login privilegiado em servidor possivelmente comprometido.
- Pausar jobs de backup e replicação para não sobrescrever pontos bons.
- Acionar o plano de resposta, a equipe multidisciplinar e a seguradora; registrar tudo com horário.

## 9.2 Fase 2: avaliação

Determinar o alcance, o vetor de entrada e, principalmente, a data da invasão. Verificar os backups na ordem: cópias imutáveis, cópias offline, repositórios comuns. Se o backup server foi perdido, instalar um novo (preferencialmente o Software Appliance) em rede isolada e importar os backups.

## 9.3 Fase 3: encontrar o último ponto limpo

- Eventos de detecção durante o backup: análise de indexação (extensões suspeitas, exclusões em massa) e análise de entropia inline (dados criptografados, notas de resgate, links onion).
- Scan Backup com Veeam Threat Hunter, antivírus integrado ou regras YARA.
- Atenção a backdoors plantados antes da criptografia: a perícia deve definir a data da invasão inicial.
- Marcar os restore points como Clean ou Infected.

## 9.4 Fase 4: ambiente limpo (clean room)

Não restaurar sobre a infraestrutura comprometida. Usar outro cluster, hosts reinstalados, outra plataforma ou nuvem, com rede inicialmente isolada e sem internet. Verificar ou reinstalar hypervisors.

## 9.5 Fase 5: ordem de restauração

- Identidade primeiro: controlador de domínio de ponto limpo, redefinição dupla da krbtgt, troca de senhas administrativas e de serviço, remoção de contas e GPOs suspeitas.
- Infraestrutura básica: DNS, DHCP, certificados, firewall.
- Bancos de dados e aplicações críticas, por ordem de impacto.
- Servidores de arquivos, aplicações secundárias e estações.

## 9.6 Fase 6: técnicas de restauração

- Secure Restore: varredura antes de concluir, com opção de abortar ou restaurar com rede desconectada.
- Instant Recovery para reduzir o tempo parado, com migração posterior.
- Staged restore para executar scripts de limpeza antes da produção.
- Restauração de arquivos quando apenas os dados foram afetados.
- Restauração para outra plataforma como medida temporária.
- Réplicas: usar ponto anterior à invasão; os mais recentes podem estar criptografados.

## 9.7 Fases 7 a 9: endurecimento, validação e obrigações

- Aplicar patches, fechar o vetor de entrada, ativar MFA, instalar EDR e monitorar intensamente antes de reconectar.
- Reconstruir o ambiente de backup segundo as boas práticas e preservar os backups antigos para perícia.
- Validar dados com os responsáveis, liberar usuários gradualmente e comunicar perdas.
- LGPD: comunicação à ANPD e aos titulares quando houver risco ou dano relevante (prazo de 3 dias úteis pela resolução da ANPD); confirmar com o jurídico. Registrar boletim de ocorrência. Não pagar resgate é a recomendação predominante.
- Relatório pós-incidente e revisão e teste do plano.

---

[← 8. Regras que mais evitam incidentes](08-regras-que-mais-evitam-incidentes.md) · [Índice](../README.md) · [10. Monitoramento da execução do backup →](10-monitoramento-da-execucao-do-backup.md)
