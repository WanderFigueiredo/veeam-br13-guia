# 3. Infraestrutura de backup

O Veeam é modular: todos os componentes podem ficar em uma única máquina em ambientes pequenos, ou ser distribuídos em vários servidores para escalar (manual a partir da p. 857).

## 3.1 Componentes principais

**Backup server:** centro de comando, em Windows ou Linux na versão 13. Coordena jobs, agendamentos, restaurações e verificações, e guarda a configuração no banco de dados. Numa instalação nova, também acumula os papéis de proxy VMware e repositório padrão.

**Backup proxy:** componente que movimenta os dados. Lê da origem, filtra, comprime e envia ao repositório. Com vários proxies, o Veeam distribui as tarefas conforme carga e conectividade.

**Modos de transporte (VMware):** Direct Storage Access (leitura direta da SAN ou NFS), Virtual Appliance (hot-add, com o proxy rodando como VM) e Network/NBD (pela rede de gerenciamento do ESXi, o mais simples e mais lento).

**Backup repository:** local onde ficam os arquivos de backup. Pode ser servidor Windows ou Linux com disco local ou DAS, compartilhamento SMB ou NFS, appliance de deduplicação (Data Domain, StoreOnce, ExaGrid e outros) ou object storage. O manual alerta para nunca configurar dois repositórios no mesmo caminho ou em caminhos aninhados.

**Hardened Repository:** repositório Linux voltado à proteção contra ransomware. Os backups ficam imutáveis por um período definido. A autenticação usa certificados ou credenciais de uso único, que não ficam armazenadas no Veeam.

## 3.2 Scale-Out Backup Repository (SOBR)

Une vários repositórios em um só, organizado em camadas:

- Performance tier: discos rápidos para os backups recentes.
- Capacity tier: object storage (S3, Azure Blob, Veeam Vault) para retenção longa, com cópia ou movimentação automática.
- Archive tier: armazenamento frio (S3 Glacier, Azure Archive) para dados raramente acessados, mais barato, porém com restauração lenta e paga.

## 3.3 Componentes auxiliares

- Guest interaction proxy: interage com o sistema operacional das VMs para processamento application-aware e indexação.
- Gateway server: faz a ponte com repositórios que não executam o Data Mover (SMB, Data Domain, StoreOnce, object storage).
- Mount server: monta o conteúdo dos backups para restauração de arquivos e itens; deve ficar no mesmo site do repositório.
- WAN accelerators: instalados em pares (origem e destino), deduplicam e fazem cache para reduzir o tráfego em links lentos.

---

[← 2. Visão geral do manual](02-visao-geral-do-manual.md) · [Índice](../README.md) · [4. Jobs de backup →](04-jobs-de-backup.md)
