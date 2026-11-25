# Guia de Planejamento e Desenvolvimento — Projeto Final SAD 2026

Material base consolidado a partir do enunciado oficial (`Projeto Final Sistemas de Apoio à Decisão 2026.pdf`) para alinhamento da dupla, tomada de decisões e guia de execução.

---

## 1. Visão Geral, Prazos e Avaliação

- **Modalidade:** Em dupla.
- **Valor:** 30 pontos.
- **Apresentação presencial (sistema funcionando + resultados):** **30/11**.
- **Entrega final no SUAP:** **01/12**.

---

## 2. Requisitos Exatos de Entrega

Ao final, a dupla deverá entregar:

1. **Relatório em PDF** contendo obrigatoriamente:
   - **a. Objetivos do sistema:** descrição do problema que ele resolve — **o que** ele classifica e **com base em quais dados** (variáveis de entrada).
   - **b. Prints da interface gráfica:** mostrando o **passo a passo** de utilização do sistema.
   - **c. Base de dados selecionada para treinamento:** informar qual base foi utilizada e incluir o **link** oficial dela.
   - **d. Resultados dos experimentos realizados pela interface gráfica**, comparando as duas técnicas:
     - Contagens de **Verdadeiros Positivos (VP)**, **Falsos Positivos (FP)**, **Verdadeiros Negativos (VN)** e **Falsos Negativos (FN)** para **cada método**.
     - Valores de **Precisão**, **Recall** e **F-Score** obtidos para **cada método**.
2. **Link para o código-fonte utilizado** (ex.: repositório no GitHub/GitLab).
3. **Apresentação em sala (30/11):** demonstração do sistema funcionando e apresentação dos resultados.

---

## 3. Como o Sistema de Apoio à Decisão (SAD) Deve Ser Construído

O tema/objetivo do sistema é livre (os 5 temas listados no PDF são apenas exemplos de referência), mas o projeto deve obedecer às seguintes **restrições obrigatórias**:

1. **Problema de classificação (preferencialmente binária):** como o relatório exige VP, FP, VN, FN, Precisão, Recall e F-Score, o problema precisa ser de classificação com duas classes bem definidas (ex.: Sim/Não, Paga/Não Paga, Cancela/Não Cancela, Fraude/Legítima).
2. **Duas técnicas obrigatórias vistas em aula:**
   - **Árvore de Decisão**
   - **Regressão Logística**
   - O sistema deve implementar **as duas** e permitir a comparação entre elas.
3. **Base de dados oficial da internet:** o treinamento deve usar uma base real disponível online (Kaggle, UCI Machine Learning Repository, INEP, etc.), com link documentado no relatório.
4. **Pré-processamento adequado a cada técnica:**
   - A Regressão Logística exige codificação de variáveis categóricas (ex.: *One-Hot Encoding*), tratamento de valores ausentes e, na prática, padronização/escala de variáveis numéricas.
   - Árvores de Decisão lidam naturalmente com quebras não lineares e exigem menos transformações de escala, mas também precisam de consistência nas colunas.
   - O pipeline aplicado na interface gráfica deve reproduzir exatamente o pré-processamento usado no treinamento de cada modelo.
5. **Interface Gráfica com o Usuário (GUI):** não pode ser apenas script de linha de comando ou notebook; precisa ser uma interface visual interativa.

---

## 4. Requisitos da Interface Gráfica (GUI)

Para atender ao enunciado e viabilizar os testes manuais e os prints do relatório, a interface deve conter:

- **Campo obrigatório de seleção do método:** seletor explícito (dropdown ou *radio buttons*) com as opções **Árvore de Decisão** e **Regressão Logística**.
- **Formulário de entrada:** campos correspondentes às variáveis (*features*) usadas no treinamento do modelo.
  - *Recomendação prática:* caso a base original tenha muitas colunas, selecione um subconjunto enxuto e interpretável (ex.: **6 a 10 variáveis principais**). Isso facilita o uso real do sistema e evita que os testes manuais fiquem excessivamente longos.
- **Botão de ação** (ex.: *"Classificar"* / *"Analisar"*) e **área de saída** mostrando claramente a classe prevista (podendo exibir também a probabilidade ou uma explicação de apoio à decisão).

---

## 5. Processo de Testes (Regra Crítica)

- **Testes estritamente manuais pela GUI:** o enunciado proíbe automatizar esta etapa (*"Não automatize este processo - o teste de ser 'manual'"*). O uso deve simular um usuário real preenchendo a interface.
- **Mesmos 12 casos nos 2 modelos (= 24 testes no total):**
  - Devem ser selecionados **pelo menos 12 exemplos de entrada**.
  - **Cada entrada** é inserida manualmente na interface e testada com **as duas técnicas** (12 testes na Árvore de Decisão + 12 testes na Regressão Logística = **24 testes**).
  - Usar os **mesmos 12 exemplos** nos dois modelos garante uma comparação justa em igualdade de condições.
- **Como escolher os 12 exemplos:**
  - Separe pelo menos 12 registros **do conjunto de teste da base oficial** (dados que **não** foram usados no treino). Dessa forma, vocês conhecem o **rótulo real** de cada exemplo para determinar VP, FP, VN e FN.
  - Procure equilibrar exemplos positivos e negativos (ex.: 6 de cada classe) para evitar divisões por zero nas métricas.
- **Fórmulas das métricas (calculadas separadamente para cada técnica):**
  - $\text{Precisão} = \frac{VP}{VP + FP}$
  - $\text{Recall (Sensibilidade)} = \frac{VP}{VP + FN}$
  - $\text{F-Score} = 2 \times \frac{\text{Precisão} \times \text{Recall}}{\text{Precisão} + \text{Recall}}$

---

## 6. Etapas de Desenvolvimento (Cronograma Sugerido até 30/11)

| Etapa | Período | Atividades Principais |
| :--- | :--- | :--- |
| **1. Alinhamento e Setup** | **21/11 (Hoje)** | Escolher tema e base de dados, definir stack tecnológica, criar repositório Git e dividir tarefas. |
| **2. Exploração e Pré-processamento** | **22/11 – 23/11** | Baixar a base, tratar nulos, selecionar as variáveis da GUI, dividir treino/teste e reservar os $\ge 12$ casos de teste manual. |
| **3. Treinamento e Exportação** | **24/11 – 25/11** | Treinar Árvore de Decisão e Regressão Logística com pipelines adequados e salvar os modelos treinados (`.joblib` / `.pkl`). |
| **4. Desenvolvimento da GUI** | **25/11 – 27/11** | Construir o formulário de entrada, o seletor de método, a integração com os modelos salvos e a exibição do resultado. |
| **5. Testes Manuais e Prints** | **28/11** | Executar os 24 testes manuais (12 casos $\times$ 2 modelos), anotar VP/FP/VN/FN, calcular Precisão/Recall/F-Score e capturar os prints do passo a passo. |
| **6. Relatório e Ensaio** | **29/11** | Redigir o relatório em PDF com todos os itens exigidos, revisar o link do código-fonte e ensaiar a apresentação de **30/11** (entrega SUAP em **01/12**). |

---

## 7. Decisões da Reunião da Dupla

Checklist de decisões para o início do desenvolvimento:

1. ~~**Tema e Base de Dados:**~~ **Definido:** Qualidade / Potabilidade da Água — dataset **Water Quality / Water Potability** (`water_potability.csv`, Kaggle). *(Ver Seção 10)*
2. ~~**Variáveis de Entrada:**~~ **Definido:** As 9 variáveis numéricas físico-químicas da base (`ph`, `Hardness`, `Solids`, `Chloramines`, `Sulfate`, `Conductivity`, `Organic_carbon`, `Trihalomethanes`, `Turbidity`).
3. **Stack Tecnológica (Pendente):**
   - Linguagem e ML (ex.: Python + `scikit-learn` + `pandas`).
   - Framework da interface gráfica (ex.: **Streamlit** ou **Gradio** pela agilidade, ou Flask/FastAPI + HTML, Tkinter, etc.).
   - Onde o código-fonte será hospedado (ex.: GitHub).
4. **Conjunto de Teste Manual (Pendente):** Definir quem separa e valida os 12 casos reais completos (6 potáveis e 6 não potáveis, sem `NaN`) antes do treinamento para evitar vazamento de dados (*data leakage*).
5. **Divisão de Responsabilidades (Pendente):** Quem assume cada frente (ou como será o trabalho em par) e quais serão os pontos de checagem internos até 29/11.

---

## 8. Exemplos de Temas Citados no Enunciado (Referência Rápida)

| # | Tema | O que classifica | Bases Recomendadas | Ponto forte na comparação |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Credit Scoring** | Se o cliente vai pagar ou não um empréstimo | *Give Me Some Credit* (Kaggle) / *German Credit Data* (UCI) | Pesos (*odds ratio*) da Regressão vs. regras "se-então" da Árvore. |
| 2 | **Churn Prediction** | Probabilidade de cancelamento do serviço | *Telco Customer Churn* (Kaggle) | Comportamento linear vs. quebras não lineares. |
| 3 | **Triagem Médica** | Presença ou ausência de condição médica | *Pima Indians Diabetes* / *cDisease* (UCI / Kaggle) | Discussão de Recall/Sensibilidade (minimizar falsos negativos). |
| 4 | **Detecção de Fraudes** | Compra legítima ou fraudulenta | *Credit Card Fraud Detection* (Kaggle) | Classes desbalanceadas (<1% fraudes) e SMOTE / pesos de classe. |
| 5 | **Evasão Escolar** | Se estudante vai abandonar ou reprovar | *Predict Students' Dropout* (UCI) / microdados INEP | Variáveis categóricas e pré-processamento diferente por técnica. |

---

## 9. Exemplo Prático Completo (Baseado no Tema 1 — Credit Scoring)

*(Os números abaixo são **ilustrativos**, apenas para demonstrar a estrutura esperada do sistema, dos testes e do relatório).*

### a) Objetivo e Base de Dados
- **Objetivo:** Classificar um solicitante de empréstimo em **Adimplente (0)** ou **Inadimplente (1)** com base em dados financeiros e cadastrais.
- **Base oficial:** *German Credit Data* (UCI Machine Learning Repository) — incluir o link oficial no relatório.
- **Variáveis na GUI (exemplo enxuto):**
  1. Idade (anos)
  2. Duração do empréstimo (meses)
  3. Valor solicitado
  4. Histórico de crédito (Bom / Regular / Ruim)
  5. Finalidade do empréstimo (Carro / Educação / Negócios / Outros)
  6. Possui poupança/reserva? (Sim / Não)

### b) Passo a Passo da Interface Gráfica (Prints)
1. Usuário abre o sistema (*"SAD — Análise de Risco de Crédito"*), preenche os 6 campos do cliente e seleciona no campo obrigatório:
   - **Método:** `(•) Árvore de Decisão` | `( ) Regressão Logística`
2. Clica em **Analisar Risco** e registra o resultado exibido na tela.
3. Mantém exatamente os mesmos dados preenchidos, altera o campo **Método** para `(•) Regressão Logística`, clica em **Analisar Risco** e registra o novo resultado.

### c) Planilha de Registro dos Testes Manuais (12 entradas $\times$ 2 modelos = 24 testes)

| Entrada | Dados Resumidos | Rótulo Real | Árvore de Decisão | Regressão Logística |
| :---: | :--- | :---: | :---: | :---: |
| **1** | 35 anos, 12m, R$ 5.000, Hist. Bom... | Adimplente (0) | Adimplente (0) → **VN** | Adimplente (0) → **VN** |
| **2** | 22 anos, 48m, R$ 25.000, Hist. Ruim... | Inadimplente (1) | Inadimplente (1) → **VP** | Inadimplente (1) → **VP** |
| **3** | 29 anos, 36m, R$ 15.000, Hist. Regular... | Inadimplente (1) | Adimplente (0) → **FN** | Inadimplente (1) → **VP** |
| **...** | *(repetir até a Entrada 12)* | ... | ... | ... |

### d) Tabela Comparativa Final no Relatório (Exemplo ilustrativo com 12 casos: 6 positivos e 6 negativos)

| Métrica | Árvore de Decisão | Regressão Logística |
| :--- | :---: | :---: |
| **Verdadeiros Positivos (VP)** | 4 | 5 |
| **Falsos Positivos (FP)** | 2 | 1 |
| **Verdadeiros Negativos (VN)** | 4 | 5 |
| **Falsos Negativos (FN)** | 2 | 1 |
| **Precisão** | $4 / (4 + 2) = 0{,}67$ (67%) | $5 / (5 + 1) = 0{,}83$ (83%) |
| **Recall** | $4 / (4 + 2) = 0{,}67$ (67%) | $5 / (5 + 1) = 0{,}83$ (83%) |
| **F-Score** | $0{,}67$ (67%) | $0{,}83$ (83%) |

---

## 10. Decisão Definitiva — Tema e Base de Dados Escolhidos (Água Potável)

### Base de Dados Oficial Selecionada
- **Nome:** **Water Quality / Water Potability** (`water_potability.csv`), publicada por **Aditya Kadiwal** no **Kaggle**.
- **Tamanho e formato:** 3.276 amostras e 10 colunas — **9 variáveis numéricas de entrada** + **1 coluna alvo binária (`Potability`: `1` = Potável, `0` = Não Potável)**.
- **Variáveis de entrada (9 campos na interface):**
  1. `ph` (equilíbrio ácido-base)
  2. `Hardness` (dureza)
  3. `Solids` (sólidos dissolvidos totais - ppm)
  4. `Chloramines` (cloraminas)
  5. `Sulfate` (sulfato)
  6. `Conductivity` (condutividade elétrica)
  7. `Organic_carbon` (carbono orgânico)
  8. `Trihalomethanes` (trihalometanos)
  9. `Turbidity` (turbidez)

### Por que essa base foi escolhida (e não alternativas brutas como UCI / Data.gov)
- Bases alternativas de estações de tratamento ou portais governamentais costumam trazer séries temporais de sensores ou relatórios brutos **sem uma coluna pronta dizendo "Potável = Sim/Não"**, o que exigiria criar regras manuais de rotulagem.
- A `water_potability.csv` já vem pronta para **classificação binária supervisionada**, é 100% numérica (zero explosão de *One-Hot Encoding*), tem tamanho enxuto para a GUI e possui referência oficial para o relatório.

### Cuidados Essenciais no Desenvolvimento e na Apresentação

1. **Valores ausentes (`NaN`) em 3 colunas:**
   - As colunas `ph`, `Sulfate` e `Trihalomethanes` possuem valores faltantes no CSV original.
   - **Regra:** nunca preencher os vazios com a mediana da tabela inteira *antes* de dividir treino e teste (evita *data leakage*). Fazer o `train_test_split` primeiro e colocar `SimpleImputer(strategy='median')` dentro do `Pipeline` do `scikit-learn`.
2. **Separar os 12 casos de teste manual *sem* valores vazios:**
   - Ao separar os $\ge 12$ exemplos do conjunto de teste para digitar na GUI (ex.: 6 de classe `1` e 6 de classe `0`), filtrar apenas **linhas completas (sem `NaN`)**. Assim, todos os 9 números reais serão digitados diretamente na tela nos 24 testes manuais.
3. **Atenção à Regressão Logística nessa base:**
   - Como há mais amostras não potáveis (~61%) do que potáveis (~39%) e parâmetros como o `pH` têm faixa ideal intermediária (6,5 a 8,5 segundo a OMS — ruim se muito baixo ou muito alto), a Regressão Logística padrão pode tender a prever quase tudo como `0`, derrubando o Recall.
   - **Solução no código:** treinar com `LogisticRegression(class_weight='balanced')` e `StandardScaler` no pipeline.
   - **Argumento para a apresentação (30/11):** se a Árvore de Decisão tiver F-Score superior ao da Regressão Logística, a justificativa técnica é direta — parâmetros químicos dependem de faixas intermediárias não lineares (capturadas por cortes "se-então" da Árvore), enquanto a Regressão Logística usa uma fronteira linear.
4. **Exibir unidades de medida e faixas típicas na GUI:**
   - Colocar o nome traduzido + unidade/faixa esperada ao lado de cada campo na interface (ex.: `pH (0 a 14)`, `Sólidos Dissolvidos (ppm)`, `Turbidez (NTU)`) para evitar erros de digitação nos 24 testes e facilitar a demonstração ao vivo.
5. **Salvar o link oficial exato da base:**
   - Assim que baixar o CSV no Kaggle, registrar o link oficial nesta seção para inclusão obrigatória no relatório PDF.
   - **Link da base (preencher ao baixar):** https://www.kaggle.com/datasets/adityakadiwal/water-potability
