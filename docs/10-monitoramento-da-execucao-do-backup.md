# 10. Monitoramento da execução do backup

## 10.1 Acompanhamento em tempo real

Pelo console (Home, Jobs, Details): History (linha do tempo das sessões), Protection Overview, Status por VM (Success, Warning, Failed), gráfico de Throughput (processado versus transferido) e Session Details, com Job View e Workload View. Na Workload View aparece o passo a passo de cada VM, incluindo o modo de transporte por disco ([hotadd], [san] ou [nbd]).

## 10.2 Interpretação das estatísticas

- Duration: comparar com o histórico.
- Processing rate: considera apenas o tempo de transferência.
- Processed, Read e Transferred: no incremental, Read deve ser bem menor que Processed; caso contrário, suspeitar do CBT.
- Dedupe e Compression: queda súbita de compressão pode indicar dados criptografados.
- Bottleneck: Source (storage de produção ou NBD), Proxy (CPU), Network (link) ou Target (repositório). Throttling indica limite configurado intencionalmente.

## 10.3 Histórico, relatórios e logs

- Logs and Events: Session Logs, Authorization Events e Malware Events.
- Relatórios HTML por job ou por sessão.
- Logs em arquivo: C:\ProgramData\Veeam\Backup (Windows) e /var/log/VeeamBackup (Linux); exportação pelo menu Help, Support Information.

## 10.4 Notificações

- E-mail global (SMTP) e por job, preferindo alertas imediatos para avisos e falhas.
- Data Resilience Daily Summary Report, resumo diário gerado por IA (requer Veeam Intelligence).
- Alerta de espaço em disco e opção de pular VMs quando o datastore de produção estiver abaixo do limite.
- SNMP, Syslog e Event Log do Windows, permitindo centralizar eventos fora do backup server.

## 10.5 Visão centralizada e integrações

- Veeam Backup Enterprise Manager: consolida vários backup servers.
- Veeam ONE: alarmes, conformidade de RPO, previsão de capacidade e monitoramento do vSphere.
- PowerShell (Get-VBRJob, Get-VBRBackupSession) e API REST (porta padrão 9419).
- Zabbix: template oficial "Veeam Backup and Replication by HTTP", com descoberta automática de jobs. Recomenda-se uma trigger para job sem execução há mais de X horas.

#Exemplo em PowerShell, executado no backup server Windows ou em uma máquina com o console instalado, para listar o resultado da última sessão de cada job:

```powershell
Import-Module Veeam.Backup.PowerShell
Get-VBRJob | ForEach-Object {
    $s = $_.FindLastSession()
    [PSCustomObject]@{
        Job       = $_.Name
        Resultado = if ($s) { $s.Result } else { 'Sem execução' }
        Inicio    = if ($s) { $s.CreationTime } else { $null }
        Fim       = if ($s) { $s.EndTime } else { $null }
    }
} | Sort-Object Resultado | Format-Table -AutoSize
```

Observação: `FindLastSession()` é um método .NET do objeto de job, não um cmdlet oficial; teste na sua versão antes de usar em automações.

## 10.6 Rotina operacional sugerida

- Diária: falhas e avisos, jobs fora da janela, eventos de malware.
- Semanal: tendência de duração e gargalos, espaço livre, snapshots órfãos, VMs sem proteção.
- Mensal: SureBackup e health check, licenças e versões, Security & Compliance Analyzer, teste manual de restauração.

Um backup também falha em silêncio: job desativado, VM nova fora dos jobs, CBT resetado ou janela estourada. O monitoramento deve observar tendências e ausências, não apenas o status vermelho.

---

[← 9. Recuperação pós-ransomware](09-recuperacao-pos-ransomware.md) · [Índice](../README.md) · [11. Interfaces de monitoramento →](11-interfaces-de-monitoramento.md)
