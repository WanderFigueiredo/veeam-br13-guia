# 7. Problemas comuns em um ecossistema Veeam

## 7.1 Snapshots no VMware

Jobs interrompidos podem deixar snapshots órfãos, que crescem até lotar o datastore e exigem consolidação. A remoção de snapshots grandes pode causar stun em VMs com muita escrita. Solução: executar em horário de baixa carga, manter espaço livre, monitorar snapshots antigos e considerar snapshot de storage ou CDP para VMs críticas.

## 7.2 CBT corrompido

Após restaurações, migração de storage ou bugs do ESXi, o CBT pode informar blocos errados, gerando incrementais inconsistentes. Correção: resetar o CBT e executar um active full.

## 7.3 Desempenho e gargalos

As estatísticas mostram o gargalo (Source, Proxy, Network ou Target). Casos clássicos: proxy caindo silenciosamente para NBD (o log mostra [nbd]); repositório sem block cloning (XFS com reflink ou ReFS tornam merges e synthetic fulls quase instantâneos, ao contrário de NTFS ou ext4); limite de tarefas simultâneas mal dimensionado.

## 7.4 Espaço no repositório

Repositório cheio faz jobs falharem, e o merge precisa de espaço temporário. Com imutabilidade, não é possível liberar espaço antes do prazo. GFS mal planejado acumula fulls rapidamente.

## 7.5 Processamento application-aware

Falhas de VSS (writers em erro, conflito com VSS de terceiros, falta de espaço para shadow copy), credenciais sem privilégio de administrador local, UAC bloqueando ADMIN$, firewall bloqueando RPC e portas dinâmicas, e conflito com outra ferramenta que também trunca logs do SQL.

## 7.6 Rede, DNS e portas

Muitos erros genéricos de conexão são DNS: o backup server não resolve o nome do ESXi exatamente como o vCenter o registrou. Firewall entre componentes e antivírus sem exclusões para o Veeam também causam falhas e lentidão.

## 7.7 Banco de configuração e servidor

Instalações antigas com SQL Express atingem o limite de 10 GB (a versão 13 usa PostgreSQL por padrão). Sem configuration backup em outro local, perder o servidor exige reconstrução manual. Perder a senha de criptografia sem Enterprise Manager torna os backups irrecuperáveis.

## 7.8 Segurança e ransomware

Erros típicos: backup server no domínio de produção, credenciais reutilizadas, console exposto sem MFA, ausência de cópia imutável ou offline, versões sem patch (o Veeam já teve CVEs explorados ativamente), NTP incorreto e SSH aberto no Hardened Repository.

## 7.9 Replicação, restauração, compatibilidade e nuvem

- Mexer em snapshots da réplica pelo vSphere quebra a cadeia; network mapping e re-IP mal configurados causam isolamento ou conflito de IP; failover plans não testados falham na hora real.
- Instant Recovery prolongado enche o cache de redo; restauração da archive tier é lenta e cara; backups nunca testados podem não restaurar.
- Atualizar vCenter ou ESXi antes do suporte do Veeam quebra os jobs; consumo de licenças pode estourar sem aviso.
- Object storage: custos de API e egress, Object Lock precisa ser habilitado na criação do bucket, links lentos atrasam o offload.

---

[← 6. Restauração](06-restauracao.md) · [Índice](../README.md) · [8. Regras que mais evitam incidentes →](08-regras-que-mais-evitam-incidentes.md)
