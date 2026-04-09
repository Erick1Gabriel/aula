🏭 Sistema de Automação de Qualidade Industrial

## 📌 Descrição
Este projeto simula um sistema de automação industrial desenvolvido em Python para substituir a inspeção manual de peças em uma linha de produção.

O sistema realiza a validação automática de peças com base em critérios de qualidade (peso, cor e comprimento), organiza o armazenamento em caixas e gera relatórios de produtividade.

---

## 🎯 Objetivo
Reduzir falhas humanas, padronizar o controle de qualidade e melhorar a eficiência operacional por meio da automação digital.

---

## ⚙️ Funcionalidades

- ✅ Cadastrar nova peça
- 📋 Listar peças (aprovadas e reprovadas)
- ❌ Remover peça cadastrada
- 📦 Fechamento automático de caixas (10 peças aprovadas)
- 📊 Geração de relatório final

---

## 🧠 Regras de Negócio

Uma peça será considerada **APROVADA** se atender a TODOS os critérios:

- Peso: entre **95g e 105g**
- Cor: **Azul** ou **Verde**
- Comprimento: entre **10cm e 20cm**

Caso contrário, será classificada como **REPROVADA**.

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- Programação estruturada
- Lógica de programação

---

## ▶️ Como Executar

1. Instale o Python 3 em sua máquina
2. Clone este repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
Acesse a pasta:

cd seu-repositorio
Execute o programa:

python main.py
🧪 Exemplo de Uso
--- SISTEMA DE QUALIDADE ---
1 - Cadastrar peça

Peso (g): 100
Cor: Azul
Comprimento (cm): 15

Peça APROVADA
Peso (g): 80
Cor: Vermelho
Comprimento (cm): 25

Peça REPROVADA
