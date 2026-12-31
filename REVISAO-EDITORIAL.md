# Revisão editorial contínua — proposta para Jô

## O que a triagem faz
Ação de leitura pública, planejada diariamente às 08h de Brasília, em propostas de alteração e por disparo manual. Após integrar este arquivo de workflow à branch padrão, o GitHub poderá agendar execuções; horários podem sofrer atraso ou indisponibilidade. Enquanto estiver apenas em uma branch de proposta, o agendamento e o disparo manual não estão ativos na branch padrão. Não envia alertas sozinho, não cria issues, não escreve no site e não publica nas redes. O resultado fica no resumo da execução. HTTP 200 não comprova identidade da conta nem conteúdo; bloqueio ou exceção é inconclusivo. Somente a data da chamada PT no formato reconhecido é verificada automaticamente.

Para testar manualmente: `python3 -m unittest discover -s tests -v` e `python3 scripts/revisao.py`. Avaliar a saída integral, inclusive inconclusivos; processo concluído não é sinônimo de revisão aprovada. A lista de URLs é ponto de partida, não cobertura completa; Jô deve confirmar as contas oficiais e acrescentar edições e redes relevantes após aprovação.

## Antes de cada publicação
- Identificar pauta, versão, plataforma, data, horário e fuso; diferenciar fato, sátira e alegação.
- Conferir cada afirmação em fonte direta com endereço específico; registrar prova, consulta, validade e conflitos; bloquear se não houver evidência.
- Revisar títulos, pessoas citadas, imagens, contexto, PT/JA/RU e destinos. Revisão por falantes competentes quando necessário.
- Escutar áudio completo, revisar legendas e acessibilidade; comprovar direitos de áudio, imagem e música para cada uso e plataforma.
- Registrar riscos, pendências, responsável e versão final. Não inserir senha, código, token, informação privada ou fonte sigilosa em repositório público.
- Jô revisa, Pintor revisa arte quando disponível, Santto autoriza diretamente o conteúdo e o destino. Conta compartilhada não comprova autoria ou aprovação.

## Depois de cada publicação
- Conferir URL pública exata, conteúdo, data, fontes, imagens, áudio e legenda em cada destino. Registrar evidência ou motivo do bloqueio, sem presumir que a publicação ocorreu.
- Reportar incidentes, propor correção e preservar histórico. Não apagar nem publicar novamente sem autorização específica.

## Fechamento diário e revisão semanal
- Diário: Jô revisa alertas, informações vencidas, edições, links, idiomas e pendências por risco; registra responsáveis e próximos passos.
- Semanal: revisar qualidade, acessibilidade, desempenho e métricas reais com fonte e data; não inventar números. Registrar sugestões e lições.
- Alterações em branch e prévia para revisão; integração e publicação dependem de autorização direta de Santto. A automação não verifica veracidade, licenças ou traduções e nunca autoriza publicação.
