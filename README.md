# 📘 Verificação Numérica do Teorema de Gauss em 3D com Python

Este repositório apresenta uma implementação computacional para a verificação numérica do **Teorema de Gauss (Teorema da Divergência)** em três dimensões, utilizando Python com NumPy e Matplotlib.

---

## 🎯 Objetivo

Demonstrar numericamente que:

Integral da divergência no volume = Fluxo do campo pela superfície fechada

Ou seja:

∭_V (div F) dV = ∬_S F · n dS

---

## 🔬 Campo Vetorial Utilizado

F(x, y, z) = (x, y, z)

### Divergência

div F = 3

Como a divergência é constante, o valor analítico esperado para uma esfera de raio R é:

4πR³

---

## 🧮 Metodologia

O código realiza duas integrações independentes:

### 1️⃣ Integral da divergência (Volume)

- Discretização cúbica do domínio tridimensional
- Aplicação de máscara para pontos internos à esfera
- Soma do tipo Riemann

Equivalente a:

∭_V 3 dV

---

### 2️⃣ Fluxo pela superfície

- Parametrização esférica com ângulos θ e φ
- Vetor normal radial
- Elemento de área:

dS = R² sin(θ) dθ dφ

- Soma numérica do fluxo:

∬_S F · n dS

---

## 📊 Resultados

O programa imprime:

- Integral da divergência (volume)
- Fluxo pela superfície
- Valor analítico esperado
- Diferença absoluta

Pequenas diferenças são esperadas devido à discretização numérica.

O erro diminui com:

- Maior resolução da malha volumétrica
- Maior resolução angular da superfície

---

## 📈 Visualização 3D

O script também gera:

- Campo vetorial tridimensional
- Superfície da esfera
- Representação visual do fluxo radial

Isso permite observar que:

- O campo é radial
- Existe geração volumétrica uniforme
- O fluxo depende apenas do conteúdo interno

---

## 📦 Requisitos

Python 3.x  
NumPy  
Matplotlib  

Instalação:

pip install numpy matplotlib

---

## ▶ Execução

python gauss_3d.py

---

## 📚 Fundamentação

O experimento valida numericamente o Teorema da Divergência, fundamental em:

- Lei de Gauss (Eletromagnetismo)
- Mecânica dos fluidos
- Transferência de calor
- Equações diferenciais parciais
- Métodos numéricos

---

## 👨‍🏫 Autor

Vitor Amadeu Souza  
Engenharia Elétrica – IME  

---

## 📄 Licença

Projeto para fins educacionais e científicos.
