# 8. Regras que mais evitam incidentes

## 8.1 Regra 1: estratégia 3-2-1-1-0

- 3 cópias dos dados (produção e dois backups).
- 2 mídias ou tecnologias diferentes.
- 1 cópia fora do site.
- 1 cópia imutável ou offline, essencial contra ransomware.
- 0 erros na verificação: backup não testado é apenas suposição.

No Veeam: job de backup para Hardened Repository local, backup copy job para outro site ou nuvem (ou capacity tier com Object Lock), e cópia offline em fita ou disco rotacionado. O período de imutabilidade deve cobrir o tempo que um invasor pode permanecer sem ser detectado (tipicamente 14 a 30 dias).

## 8.2 Regra 2: isolar e endurecer o backup server

- Fora do domínio de produção: floresta AD de gerenciamento separada em ambientes grandes, ou workgroup em ambientes médios e pequenos.
- Rede isolada, apenas portas necessárias, protocolos obsoletos desativados (SSL 2.0/3.0, TLS 1.0/1.1, SMB1, LLMNR, NetBIOS).
- Nenhum acesso de entrada pela internet; administração remota por jump server sem credenciais salvas.
- Menor privilégio para contas de serviço; MFA no console; Security Officer e four-eyes authorization para ações sensíveis.
- Serviços remotos desnecessários desligados; SSH por chave no Linux; preferir Veeam Software Appliance e Infrastructure Appliance (Rocky Linux endurecido, DISA STIG e FIPS).
- Atualizações em dia e assinatura dos security advisories.
- Executar periodicamente o Security & Compliance Analyzer.
- Guardar a senha de criptografia fora do Veeam e configurar o configuration backup criptografado em outro repositório.

## 8.3 Regra 3: repositórios bem escolhidos e dimensionados

- Usar XFS com reflink (ativado na formatação) ou ReFS para obter Fast Clone.

Exemplo de formatação de um volume XFS para repositório Linux com Fast Clone (ajuste o dispositivo ao seu ambiente; o comando apaga o conteúdo do disco):

```bash
mkfs.xfs -b size=4096 -m reflink=1,crc=1 /dev/sdX
```

- Hardened Repository dedicado, com SSH desligado, NTP confiável e acesso físico e fora de banda restrito.
- Dimensionar pela taxa de alteração, retenção, GFS e folga para merges; planejar expansão antes de 80% de ocupação.
- Ajustar o limite de tarefas simultâneas a CPU e RAM (referência: uma tarefa por núcleo).

## 8.4 Regra 4: testar as restaurações

- Health check com storage-level corruption guard.
- SureBackup em modo leve (integridade e malware) e em modo completo (laboratório virtual com application groups).
- SureReplica para réplicas.
- Testes manuais documentados e cronometrados, inclusive o cenário de perda total do backup server.

## 8.5 Regra 5: monitorar continuamente

Acompanhar resultados de jobs (inclusive avisos), espaço em repositórios e datastores, snapshots órfãos, duração e gargalos, eventos de malware, licenças, certificados e compatibilidade de versões. Veeam ONE e integrações (Zabbix via API REST) completam o monitoramento.

Em resumo: a regra 1 garante uma cópia sobrevivente, a 2 impede o atacante de alcançá-la, a 3 mantém o desempenho, a 4 prova que a restauração funciona e a 5 avisa antes de algo quebrar.

---

[← 7. Problemas comuns em um ecossistema Veeam](07-problemas-comuns-em-um-ecossistema-veeam.md) · [Índice](../README.md) · [9. Recuperação pós-ransomware →](09-recuperacao-pos-ransomware.md)
