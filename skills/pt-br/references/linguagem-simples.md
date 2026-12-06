# Linguagem técnica simples

Consulte quando precisar de exemplos de simplificação, fluxo de leitura, diagramas ou redução de texto.

## Cortar sem perder informação

Antes:

> Para que seja possível dar continuidade ao processo de cadastro, é necessário que você realize a confirmação do seu endereço de e-mail por meio do link enviado.

Depois:

> Confirme seu e-mail pelo link enviado para continuar o cadastro.

A versão curta mantém a ação, o meio e a finalidade.

## Explicar o termo necessário

Antes:

> A cobrança é idempotente para requisições com a mesma chave.

Depois, para quem não conhece o termo:

> Repetir o pedido com a mesma chave não gera outra cobrança. Esse comportamento se chama idempotência.

A explicação cresceu, mas ficou mais clara. Preserve a condição "com a mesma chave". Não substitua o termo por uma ideia vaga, como "segurança".

## Manter o fluxo de leitura

Unir pela causa. Antes:

> O teste falhou. O token expirou. O servidor respondeu 401.

Depois:

> O teste falhou porque o token expirou, e o servidor respondeu 401.

Dado antes do novo. Antes:

> A fila recebe os pedidos. Um worker processa cada pedido. O resultado vai para o banco.

Depois:

> A fila recebe os pedidos, e um worker processa cada um. O resultado desse processamento vai para o banco.

A segunda frase começa pelo que a primeira acabou de apresentar.

Dois-pontos para anunciar a explicação. Antes:

> O deploy tem uma regra. Ele só roda com os testes verdes.

Depois:

> O deploy tem uma regra: só roda com os testes verdes.

Dividir a frase longa onde o assunto muda. Antes:

> O serviço lê o arquivo de configuração na inicialização e valida cada campo, e se algum campo obrigatório faltar ele encerra com erro, mas os campos opcionais recebem um valor padrão que pode ser alterado depois pela interface.

Depois:

> Na inicialização, o serviço lê o arquivo de configuração e valida cada campo. Se faltar um campo obrigatório, ele encerra com erro. Os campos opcionais recebem um valor padrão, que pode ser alterado depois pela interface.

A condição fica na mesma frase da consequência. O ponto entra na passagem dos campos obrigatórios para os opcionais.

## Mostrar um fluxo

Use um diagrama quando as alternativas forem mais fáceis de acompanhar visualmente:

```mermaid
flowchart TD
    A[Receber pedido] --> B{Há resposta válida no cache?}
    B -->|Sim| C[Usar resposta salva]
    B -->|Não| D[Consultar banco de dados]
    C --> E[Enviar resposta]
    D --> E
```

O cache guarda respostas para reutilização. Se houver uma resposta válida salva, o sistema a envia. Caso contrário, consulta o banco de dados.

Se o ambiente não renderizar Mermaid, use um esquema em texto com as mesmas condições. Uma instrução simples, como "Salve o arquivo", dispensa diagrama.

## Conferir a redução

Compare as versões completas, incluindo os rótulos do diagrama. A comparação é por leitura e fica na revisão interna.

Prefira a versão menor quando ambas explicarem a mesma coisa. Se um corte esconder uma condição ou exigir conhecimento que o leitor não tem, restaure a explicação.

## Medir leiturabilidade

Use somente quando pedirem uma métrica e houver ferramenta para contar palavras, frases e sílabas. Sem ferramenta, diga que o número é estimativa.

Flesch-PT (Martins et al., 1996) = 248,835 − 1,015 × (palavras ÷ frases) − 84,6 × (sílabas ÷ palavras). Mire 50 ou mais para público geral. A pontuação não substitui a revisão de sentido.

## Fonte e adaptação

[Guia prático do português simplificado para documentos acessíveis](https://iparadigma.org.br/wp-content/uploads/2025/10/Guia_pratico_do_portugues_simplificado_digital.pdf). Mirella Balestero et al. Ibict, 2023. Licença CC BY 4.0.

Páginas de referência: 16, 28, 34 e 38 a 43. O guia orienta a escolha de palavras, a explicação de termos e a ligação entre ideias. Os exemplos acima são próprios da PT-BR. A preferência por diagramas e a checagem de tamanho são adaptações desta skill.
