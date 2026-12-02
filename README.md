# Veeam Backup & Replication 13: guia consolidado em português

Guia prático em português sobre o Veeam Backup & Replication 13, cobrindo arquitetura, operação, monitoramento, resposta a ransomware e recuperação de máquinas virtuais em VMware vSphere e Microsoft Hyper-V.

O conteúdo foi elaborado a partir do estudo do [Veeam Backup & Replication 13 User Guide](https://helpcenter.veeam.com/) (build 13.0.1.180, novembro de 2025) e de boas práticas de mercado. **Não é uma tradução do manual oficial**: é um material explicativo próprio, com referências às páginas do PDF em inglês para consulta dos detalhes.

## Versão navegável

Site com menu lateral, busca e navegação por capítulos: https://wanderfigueiredo.github.io/veeam-br13-guia/

Para atualizar o site depois de editar os capítulos em `docs/`, execute `python3 tools/build_index.py .` (requer `pip install markdown`).

## Download

Versão completa em Word, com capa e sumário: [Veeam_BR13_Guia_Consolidado.docx](downloads/Veeam_BR13_Guia_Consolidado.docx). No GitHub, abra o arquivo e clique em "Download raw file" para baixar.

Os exemplos de código (XFS e PowerShell) estão apenas na versão Markdown.

## Conteúdo

1. [Sobre este documento](docs/01-sobre-este-documento.md)
2. [Visão geral do manual](docs/02-visao-geral-do-manual.md)
3. [Infraestrutura de backup](docs/03-infraestrutura-de-backup.md)
4. [Jobs de backup](docs/04-jobs-de-backup.md)
5. [Replicação](docs/05-replicacao.md)
6. [Restauração](docs/06-restauracao.md)
7. [Problemas comuns em um ecossistema Veeam](docs/07-problemas-comuns-em-um-ecossistema-veeam.md)
8. [Regras que mais evitam incidentes](docs/08-regras-que-mais-evitam-incidentes.md)
9. [Recuperação pós-ransomware](docs/09-recuperacao-pos-ransomware.md)
10. [Monitoramento da execução do backup](docs/10-monitoramento-da-execucao-do-backup.md)
11. [Interfaces de monitoramento](docs/11-interfaces-de-monitoramento.md)
12. [Recuperação de máquinas virtuais (VMware e Hyper-V)](docs/12-recuperacao-de-maquinas-virtuais-vmware-e-hyper-v.md)

## Para quem é este guia

- Analistas de infraestrutura que administram ou vão implantar o Veeam.
- Profissionais estudando para certificações como o VMCE.
- Equipes que precisam montar runbooks de backup, DR e resposta a incidentes.

## Avisos

- Este projeto não tem vínculo com a Veeam Software. Veeam e Veeam Backup & Replication são marcas registradas da Veeam Software; VMware vSphere é marca da Broadcom; Hyper-V é marca da Microsoft.
- As informações refletem a versão 13 do produto. Confirme sempre na documentação oficial antes de aplicar em produção, especialmente requisitos, portas e limitações.
- Procedimentos de segurança e resposta a incidentes devem ser adaptados à realidade e às políticas da sua organização. Os aspectos legais citados (LGPD) não constituem orientação jurídica.

## Contribuições

Correções e sugestões são bem-vindas via issues e pull requests.

## Licença

Conteúdo licenciado sob [CC BY 4.0](LICENSE). Você pode reutilizar e adaptar o material, inclusive comercialmente, desde que cite o autor.

## Autor

Wander Luís Bernardo de Figueirêdo
