# Braço robótico de quatro servos

Controle de um braço robótico de quatro servos (base, ombro, cotovelo e garra) em Python. O programa converte o
ângulo de cada junta em largura de pulso e move as juntas aos poucos, para o braço não dar trancos. Roda no modo
simulado, sem hardware, ou numa Raspberry Pi com a placa PCA9685.

| | |
|---|---|
| **Contexto no LARA** | Demonstração do modelo de repositório do laboratório |
| **Responsável** | Genilson Silva de Araújo Júnior ([GitHub](https://github.com/GenilsonJrs)) |
| **Situação** | ativo |
| **Trabalho relacionado** | nenhum |

## Equipe

| Nome | Papel | Contato |
|---|---|---|
| Genilson Silva de Araújo Júnior | Desenvolvimento | [GitHub](https://github.com/GenilsonJrs) |

## Como instalar

Funciona no Windows e no Linux, com Python 3.10 ou mais novo. No modo simulado não há nada a instalar além do Python.

```bash
git clone https://github.com/lara-unb/projeto-demo-braco-robotico.git
cd projeto-demo-braco-robotico
```

## Como rodar

```bash
python braco.py
```

Quando funciona, aparece na tela o pulso enviado a cada junta, passo a passo:

```
base      canal 0    90.0 graus   1500.0 us
ombro     canal 1    90.0 graus   1500.0 us
```

## Demonstração

Saída real do comando `python braco.py` no modo simulado (15/12/2026): as quatro juntas vão à posição inicial e
depois a base gira para 45 graus enquanto o ombro sobe para 120.

## Estrutura

| Arquivo | O que tem |
|---|---|
| `braco.py` | conversão de ângulo em pulso e o movimento suave das juntas |

## Hardware e interfaces

| Peça | Ligação |
|---|---|
| Raspberry Pi | I²C: `SDA → GPIO2`, `SCL → GPIO3` |
| PCA9685 | servos nos canais 0 (base), 1 (ombro), 2 (cotovelo) e 3 (garra) |
| Servos | 3× MG996R e 1× SG90, com fonte de 5 V separada |

## Ambiente testado

| Item | Versão |
|---|---|
| Sistema | Windows 11 |
| Python | 3.13 |
| ROS | não usa |
| Último teste | 15/12/2026, Genilson |

## Como contribuir

Siga o [guia de contribuição do LARA](https://github.com/lara-unb/.github/blob/main/CONTRIBUTING.md). Antes de
juntar na `main`, confira o [checklist](https://github.com/lara-unb/.github/blob/main/CHECKLIST.md).

## Como citar

Use o botão **Cite this repository** (arquivo `CITATION.cff`).

## Licença

[MIT](LICENSE).
