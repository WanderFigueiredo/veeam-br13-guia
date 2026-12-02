# 6. Restauração

Tipos principais (p. 2249 a 2450):

- Instant Recovery: a VM sobe em minutos direto do backup, via vPower NFS no VMware, com desempenho limitado até ser migrada.
- Entire VM restore: extrai a VM inteira para o storage de produção, com desempenho total; o staged restore permite executar scripts antes de liberar.
- Restauração de discos, de arquivos da VM (VMX, VMDK) e Instant Disk Recovery.
- Restauração de arquivos do sistema convidado, usando o mount server.
- Veeam Explorers: itens de aplicação (Exchange, AD, SQL, Oracle).
- Restauração entre plataformas: Hyper-V, Proxmox, Nutanix AHV, Azure, AWS EC2 e Google Cloud.

Backups de versões antigas podem ser restaurados em versões novas, mas o contrário não. Para verificação existem SureBackup (backups) e SureReplica (réplicas), que ligam as VMs em laboratório virtual isolado, além de um modo leve que apenas checa integridade e conteúdo.

---

[← 5. Replicação](05-replicacao.md) · [Índice](../README.md) · [7. Problemas comuns em um ecossistema Veeam →](07-problemas-comuns-em-um-ecossistema-veeam.md)
