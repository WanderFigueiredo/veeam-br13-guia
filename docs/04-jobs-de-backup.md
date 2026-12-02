# 4. Jobs de backup

O Veeam faz backup em nível de imagem, sem agente dentro da VM (p. 1750 a 2025). O fluxo é: snapshot da VM no vCenter; leitura dos blocos pelo proxy usando CBT (Changed Block Tracking) nos incrementais; descarte de blocos zerados e de swap; compressão e deduplicação; gravação no repositório; consolidação do snapshot.

Um job define o que proteger, para onde, quando e como. Os arquivos gerados são VBK (full), VIB (incremental) e arquivos de metadados.

## 4.1 Métodos de backup

- Forever forward incremental: um full inicial seguido apenas de incrementais; ao estourar a retenção, o full mais antigo é mesclado ao incremental seguinte. Menor uso de espaço.
- Forward incremental (padrão): inclui fulls periódicos, que podem ser synthetic full (montado no repositório, sem tocar na produção) ou active full (releitura completa da VM).
- Reverse incremental: marcado como obsoleto na versão 13.

## 4.2 Retenção

Na versão 13 a retenção de curto prazo é definida em dias (padrão de 7). A retenção por número de restore points deixou de existir em jobs novos, mas jobs antigos continuam funcionando. Para longo prazo existe o GFS (fulls semanais, mensais e anuais). Nunca apague arquivos da cadeia manualmente: um elo perdido inutiliza os pontos dependentes.

## 4.3 Processamento application-aware e backup copy

Para VMs com SQL Server, Exchange, Active Directory, Oracle e similares, o Veeam usa VSS para garantir consistência e pode truncar logs de transação, além de fazer backup frequente de logs (SQL, Oracle archived logs, PostgreSQL WAL). O backup copy job leva cópias dos backups para um segundo repositório, viabilizando a regra 3-2-1.

---

[← 3. Infraestrutura de backup](03-infraestrutura-de-backup.md) · [Índice](../README.md) · [5. Replicação →](05-replicacao.md)
