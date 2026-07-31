API de Análise de Desempenho de Alunos.

A ideia é receber uma lista de notas e devolver métricas como:
(✔, ❌)
média, (.mean())
mediana, (.median())
moda, (.mode())
variância, (.variance())
desvio padrão, (.stdev())
nota mínima, (.min())
nota máxima e uma (.max())
classificação final, por exemplo: aprovado, recuperação ou reprovado. 

Isso te obriga a repetir a mesma arquitetura do projeto atual, mas com mais regras de negócio e mais casos de teste.

O que você praticaria

separação entre regra de negócio e biblioteca externa
validação de payload
tratamento de erros centralizado
factories para montar as dependências
rotas organizadas por responsabilidade
testes unitários e de integração
Estrutura sugerida

drivers/: implementação com NumPy ou cálculo manual
calculators/: uma classe por operação ou por grupo de métricas
errors/: erros de validação e controlador de erro         
factories/: montagem dos calculadores
routes/: endpoints da API
tests/: cenários de sucesso e falha
Regras interessantes para fixação

negar listas vazias
negar valores negativos, se o domínio exigir nota entre 0 e 10
validar tipo dos dados
retornar classificação com base na média final
testar números com casas decimais
Exercício em níveis

Versão 1: só média, mínimo, máximo e validação.
Versão 2: mediana, moda, variância e desvio padrão.
Versão 3: regras de aprovação e mensagens de erro bem definidas.
Versão 4: testes cobrindo casos limites e dados inválidos.