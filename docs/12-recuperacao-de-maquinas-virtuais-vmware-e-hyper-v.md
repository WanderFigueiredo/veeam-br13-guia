# 12. Recuperação de máquinas virtuais (VMware e Hyper-V)

## 12.1 Escolha do método

- Instant Recovery: VM no ar em minutos, com desempenho limitado e finalização obrigatória.
- Entire VM Restore: cópia completa, desempenho total, sem finalização.
- Quick Rollback: restauração ao local original devolvendo apenas blocos alterados via CBT; indicado para problemas no sistema operacional, não para falhas de hardware, storage ou energia.
- Restauração de discos, quando apenas um disco precisa voltar.
- Restauração de arquivos ou itens, quando a VM está íntegra.

## 12.2 Verificações prévias

Restore point correto (último limpo em caso de malware), estado da VM original, espaço no destino, dependências especiais (DC, banco de dados) e comunicação aos envolvidos.

## 12.3 Restauração completa no VMware

Assistente Full VM Restore (Restore, VMware vSphere, Entire VM restore):

- Passo 1: abrir o assistente.
- Passo 2: selecionar as VMs.
- Passo 3: escolher o restore point.
- Passo 4: escolher o modo (local original, novo local ou staged restore) e os proxies (recomendado pelo menos dois).
- Passos 5 a 8: host, resource pool, datastore e formato de disco, pasta e nome.
- Passo 9: mapeamento de rede.
- Passo 10: Secure Restore (VMs Windows).
- Passo 11: staged restore (laboratório virtual, application group, script e credenciais).
- Passos 12 e 13: motivo, revisão e opção de ligar a VM.

Pontos de atenção: restaurar ao local original substitui a VM e mantém os jobs; novo local cria VM nova que precisa ser incluída nos jobs; mesmo nome e mesma pasta apagam a original. Direct SAN restaura apenas discos thick. O Veeam verifica CRC e reenvia blocos corrompidos. Discos vRDM viram VMDK (exceto com quick rollback); Fault Tolerance deve ser reativado manualmente; atenção à versão de hardware virtual.

## 12.4 Instant Recovery no VMware

O vPower NFS publica o backup como datastore NFS no ESXi e a VM é ligada a partir dele; as gravações vão para um cache separado. O IRCache precisa de espaço livre igual à RAM da VM mais 200 MB, ou as gravações podem ser redirecionadas a um datastore do vSphere (não vVol).

Finalização no nó Instant Recovery:

- Testar com Open VM console (requer VMware Remote Console).
- Migrate to production: Storage vMotion (sem redirecionamento) ou Quick Migration. Ao migrar para o mesmo datastore cluster usado no redirecionamento, marcar Force Veeam transport usage.
- Stop publishing: descarta as alterações; na restauração ao local original remove também a VM original.

## 12.5 Restauração completa no Hyper-V

Passos: VMs, restore points, modo, host, armazenamento (volume local, CSV ou SMB3), mapeamento de rede, nome e UUID, Secure Restore, staged restore, motivo e revisão.

- Local original: apaga a original e restaura com os mesmos identificadores; jobs continuam funcionando.
- Novo local: o manual recomenda novo nome e novo UUID se a original ainda existir.
- O host de destino deve ter versão igual ou superior à do host de origem.
- A partir do Hyper-V 2016, após um quick rollback o CBT é resetado e é preciso um incremental antes de outro quick rollback; não funciona com Hyper-V Replica.
- Em storage SMB3 não Windows pode surgir um aviso sobre integrity bit, que pode ser ignorado.

## 12.6 Instant Recovery no Hyper-V

O Veeam cria uma VM vazia (geração definida pela origem: EFI gera Geração 2, BIOS gera Geração 1) e um driver no host redireciona as leituras para o backup. Na migração, Data Movers copiam os dados em segundo plano e o desempenho melhora progressivamente.

- O host não pode ter a opção "Disable changed block tracking for this host" marcada.
- A VM restaurada mantém o MAC original; desligar a original se estiver no mesmo host.
- Após migrar para destino diferente, a VM original permanece e deve ser removida manualmente.

## 12.7 Recuperação entre plataformas

Backups de VMware podem subir no Hyper-V e vice-versa, além de Proxmox, Nutanix AHV, Azure, AWS e Google Cloud. Atenção a drivers, remoção das VMware Tools, nomes de interfaces Linux e hardware padrão em alguns destinos (por exemplo, Nutanix com 2 CPUs, 4 GB de RAM e sem rede).

## 12.8 Checklist pós-restauração

- Rede: IP, gateway, DNS e VLAN.
- Domínio: relação de confiança (reingresso ou Reset-ComputerMachinePassword).
- Controladores de domínio: restauração não autoritativa com application-aware; evitar USN rollback.
- Aplicações, horário (NTP) e licenças dependentes de MAC ou UUID.
- Incluir a VM nos jobs e executar um backup imediato.
- Remover VMs antigas, encerrar sessões de Instant Recovery e documentar o procedimento.

---

[← 11. Interfaces de monitoramento](11-interfaces-de-monitoramento.md) · [Índice](../README.md)
