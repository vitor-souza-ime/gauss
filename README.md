# 📘 Verificação Numérica do Teorema de Gauss em 3D com Python

Este repositório apresenta uma implementação computacional para a verificação numérica do **Teorema de Gauss (Teorema da Divergência)** em três dimensões, utilizando Python e as bibliotecas científicas NumPy e Matplotlib.

O projeto combina:

- ✔ Fundamentação matemática
- ✔ Cálculo numérico de integrais
- ✔ Visualização gráfica 3D
- ✔ Comparação com solução analítica
- ✔ Análise de erro numérico

---

## 🎯 Objetivo

Demonstrar numericamente que:

\[
\iiint_V (\nabla \cdot \mathbf{F})\, dV
=
\iint_S \mathbf{F} \cdot \mathbf{n}\, dS
\]

para um campo vetorial simples definido sobre uma esfera.

---

## 🔬 Campo Vetorial Utilizado

\[
\mathbf{F}(x,y,z) = (x,y,z)
\]

### Divergência

\[
\nabla \cdot \mathbf{F} = 3
\]

Como a divergência é constante, o valor analítico esperado para uma esfera de raio \(R\) é:

\[
4\pi R^3
\]

---

## 🧮 Metodologia

O código realiza duas integrações independentes:

### 1️⃣ Integral da divergência (Volume)

- Discretização cúbica do domínio tridimensional
- Aplicação de máscara booleana para pontos internos à esfera
- Soma discreta do tipo Riemann

\[
\iiint_V 3 \, dV
\]

---

### 2️⃣ Fluxo pela superfície

- Parametrização esférica usando coordenadas \(\theta\) e \(\phi\)
- Cálculo do vetor normal radial
- Cálculo do elemento de área:

\[
dS = R^2 \sin\theta \, d\theta \, d\phi
\]

- Soma numérica da integral superficial:

\[
\iint_S \mathbf{F} \cdot \mathbf{n} \, dS
\]

---

## 📊 Resultados Esperados

O programa imprime na CLI:

- Integral volumétrica
- Fluxo superficial
- Valor analítico
- Diferença absoluta

Pequenas diferenças são esperadas devido à discretização numérica.

O erro relativo tende a diminuir conforme aumenta-se:

- Número de pontos da malha volumétrica
- Resolução angular da superfície

---

## 📈 Visualização 3D

O script também gera:

- Campo vetorial tridimensional
- Superfície da esfera
- Representação visual do fluxo radial

Isso permite observar geometricamente que:

- O campo é radial
- Existe geração volumétrica uniforme
- O fluxo cresce com o volume interno

---

## 📦 Requisitos

- Python 3.x
- NumPy
- Matplotlib

Instalação:

```bash
pip install numpy matplotlib
````

---

## ▶ Como Executar

```bash
python gauss_3d.py
```

---

## 📚 Fundamentação Teórica

O experimento valida numericamente o **Teorema da Divergência**, que estabelece que o fluxo total que atravessa uma superfície fechada é igual à soma das fontes internas no volume delimitado.

Esse resultado é fundamental em:

* Eletromagnetismo (Lei de Gauss)
* Mecânica dos fluidos
* Transferência de calor
* Equações diferenciais parciais
* Métodos numéricos

---

## 🎓 Contribuição Didática

O projeto pode ser utilizado como:

* Ferramenta pedagógica em Cálculo Vetorial
* Experimento computacional em Física Matemática
* Introdução à integração numérica 3D
* Base para estudos de convergência numérica

---

## 👨‍🏫 Autor

Vitor Amadeu Souza

---

## 📄 Licença

Este projeto é destinado a fins educacionais e científicos.


Qual estilo o senhor prefere para o repositório?
```
