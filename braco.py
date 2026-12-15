"""Controle de um braço robótico de quatro servos (base, ombro, cotovelo e garra).

Converte o ângulo de cada junta em largura de pulso e move as juntas aos poucos,
para o braço não dar trancos. Roda no modo simulado, sem hardware, ou numa
Raspberry Pi com a placa PCA9685.
"""

import math
import time

JUNTAS = {"base": 0, "ombro": 1, "cotovelo": 2, "garra": 3}
PULSO_MIN_US = 500
PULSO_MAX_US = 2500


def angulo_para_pulso(angulo):
    """Converte um ângulo em graus na largura de pulso do servo.

    Args:
        angulo: ângulo da junta, de 0 a 180 graus.

    Returns:
        Largura do pulso em microssegundos.

    Raises:
        ValueError: se o ângulo estiver fora de 0 a 180 graus.
    """
    if not 0 <= angulo <= 180:
        raise ValueError(f"ângulo fora do limite: {angulo}")
    return PULSO_MIN_US + (PULSO_MAX_US - PULSO_MIN_US) * angulo / 180


class Braco:
    """Braço de quatro servos, com a posição atual de cada junta."""

    def __init__(self, simulado=True):
        """Cria o braço na posição inicial.

        Args:
            simulado: se verdadeiro, só mostra os pulsos na tela, sem hardware.
        """
        self.simulado = simulado
        self.angulos = {junta: 90.0 for junta in JUNTAS}

    def enviar(self, junta, angulo):
        """Envia o pulso de uma junta para a placa, ou para a tela no modo simulado.

        Args:
            junta: nome da junta (base, ombro, cotovelo ou garra).
            angulo: ângulo de destino, em graus.
        """
        pulso = angulo_para_pulso(angulo)
        if self.simulado:
            print(f"{junta:9s} canal {JUNTAS[junta]}  {angulo:6.1f} graus  {pulso:7.1f} us")
        self.angulos[junta] = angulo

    def mover(self, destino, passos=20, intervalo=0.02):
        """Leva as juntas até os ângulos de destino em pequenos passos.

        Args:
            destino: dicionário com o ângulo final de cada junta.
            passos: em quantos passos o movimento é dividido.
            intervalo: tempo entre um passo e outro, em segundos.
        """
        inicio = dict(self.angulos)
        for i in range(1, passos + 1):
            fracao = (1 - math.cos(math.pi * i / passos)) / 2
            for junta, final in destino.items():
                self.enviar(junta, inicio[junta] + (final - inicio[junta]) * fracao)
            time.sleep(intervalo)

    def posicao_inicial(self):
        """Leva o braço à posição inicial, com a garra aberta."""
        self.mover({"base": 90, "ombro": 90, "cotovelo": 90, "garra": 30})


if __name__ == "__main__":
    braco = Braco(simulado=True)
    braco.posicao_inicial()
    braco.mover({"base": 45, "ombro": 120, "cotovelo": 60})
