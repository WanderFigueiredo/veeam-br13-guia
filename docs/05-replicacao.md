# 5. Replicação

A replicação cria uma cópia exata da VM no formato nativo do hypervisor, em um host de destino, mantida em sincronia (p. 2026 a 2248). A réplica não é comprimida e fica pronta para ligar, o que garante RTO muito baixo. O manual recomenda replicação quando o RPO aceitável é de horas.

O primeiro ciclo copia a VM inteira; os seguintes viram snapshots na réplica, e cada snapshot é um restore point. Não manipule snapshots nem ligue a réplica diretamente pelo vSphere Client: faça tudo pelo Veeam.

## 5.1 Recursos do job de replicação

- Network mapping: conecta a réplica a outra rede no site de DR.
- Re-IP: altera o IP de VMs Windows ao ligar a réplica.
- Seeding: carga inicial a partir de um backup, para não trafegar tudo pelo link.

## 5.2 Operações de DR

- Failover: liga a réplica em estado temporário.
- Permanent failover: assume a réplica como nova produção.
- Undo failover: desfaz e descarta as alterações feitas na réplica.
- Failback: devolve a operação à produção, sincronizando as alterações (para a VM original, uma VM já restaurada ou um novo local).
- Planned failover: migração controlada sem perda de dados.
- Failover plans: roteiros com ordem de ligação e intervalos entre VMs.

## 5.3 CDP (Continuous Data Protection)

Para RPO de segundos, o CDP replica continuamente as gravações de I/O usando VAIO, sem snapshots. Exige CDP proxies e um filtro instalado nos hosts ESXi. O journal guarda pontos de curto prazo por até 168 horas.

---

[← 4. Jobs de backup](04-jobs-de-backup.md) · [Índice](../README.md) · [6. Restauração →](06-restauracao.md)
