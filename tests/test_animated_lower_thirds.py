from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from animated_lower_thirds import (
    criar_lowers_da_liturgia,
    gerar_configuracao_importacao,
    gerar_e_validar_json_dos_lowers,
)
from buscar_liturgia import LiturgiaDoDia


def liturgia_exemplo() -> LiturgiaDoDia:
    return LiturgiaDoDia(
        titulo="Solenidade de São José",
        leitura1="Leitura do Livro do Profeta Isaías (Is 7,10-14)",
        salmo="Responsório Sl 22(23),1-3a.3b-4.5.6",
        evangelho="Proclamação do Evangelho de Jesus Cristo segundo Lucas (Lc 1,26-38)",
        leitura2="Leitura da Carta de São Paulo aos Romanos (Rm 4,13.16-18.22)",
    )


class AnimatedLowerThirdsTests(unittest.TestCase):
    def test_cria_lowers_com_pix_preces_e_leitura2(self) -> None:
        lowers = criar_lowers_da_liturgia(
            liturgia_exemplo(),
            celebrante="Pe. João",
            chave_pix="pix@example.com",
            preces="ouvi-nos, Senhor",
        )

        self.assertEqual(lowers[0].info, "Pe. João")
        self.assertEqual(lowers[-1].nome, "PIX DA PARÓQUIA")
        self.assertEqual(lowers[-1].info, "pix@example.com")

        preces = next(lower for lower in lowers if lower.nome == "PRECES")
        self.assertEqual(preces.slot, 5)
        self.assertEqual(preces.info, "R. ouvi-nos, Senhor")

    def test_liturgia_com_segunda_leitura(self) -> None:
        """Teste 1: Com 2ª leitura -> Slot 1=1ª, 2=Salmo, 3=2ª, 4=Evangelho."""
        lowers = criar_lowers_da_liturgia(liturgia_exemplo(), preces="")
        leituras = [l for l in lowers if l.painel == 2]

        self.assertEqual(len(leituras), 4)
        self.assertEqual(leituras[0].slot, 1)
        self.assertEqual(leituras[0].nome, "Primeira Leitura")
        self.assertEqual(leituras[1].slot, 2)
        self.assertEqual(leituras[1].nome, "Salmo Responsorial")
        self.assertEqual(leituras[2].slot, 3)
        self.assertEqual(leituras[2].nome, "Segunda Leitura")
        self.assertEqual(leituras[3].slot, 4)
        self.assertEqual(leituras[3].nome, "Evangelho")

    def test_liturgia_sem_segunda_leitura(self) -> None:
        """Teste 2: Sem 2ª leitura -> Slot 1=1ª, 2=Salmo, 3=Evangelho."""
        liturgia_sem_l2 = LiturgiaDoDia(
            titulo="Segunda-feira",
            leitura1="Leitura da Carta aos Romanos (Rm 8,1-4)",
            salmo="Responsório Sl 23",
            evangelho="Evangelho segundo Lucas (Lc 6,6-11)",
            leitura2=None,
        )
        lowers = criar_lowers_da_liturgia(liturgia_sem_l2, preces="")
        leituras = [l for l in lowers if l.painel == 2]

        self.assertEqual(len(leituras), 3)
        self.assertEqual(leituras[0].slot, 1)
        self.assertEqual(leituras[0].nome, "Primeira Leitura")
        self.assertEqual(leituras[1].slot, 2)
        self.assertEqual(leituras[1].nome, "Salmo Responsorial")
        self.assertEqual(leituras[2].slot, 3)
        self.assertEqual(leituras[2].nome, "Evangelho")

    def test_com_preces_e_sem_preces(self) -> None:
        """Teste 3 e 4: Com PRECES (último slot) e Sem PRECES (não cria lower)."""
        # Com preces (sem 2ª leitura -> slot 4)
        liturgia_sem_l2 = LiturgiaDoDia(
            titulo="Segunda-feira",
            leitura1="1Cor 5,1-8",
            salmo="Sl 5",
            evangelho="Lc 6,6-11",
            leitura2=None,
        )
        lowers_com_preces = criar_lowers_da_liturgia(liturgia_sem_l2, preces="ouvi-nos, Senhor")
        preces = next((l for l in lowers_com_preces if l.nome == "PRECES"), None)
        self.assertIsNotNone(preces)
        self.assertEqual(preces.slot, 4)
        self.assertEqual(preces.info, "R. ouvi-nos, Senhor")

        # Sem preces
        lowers_sem_preces = criar_lowers_da_liturgia(liturgia_sem_l2, preces="")
        self.assertIsNone(next((l for l in lowers_sem_preces if l.nome == "PRECES"), None))

    def test_com_pix_e_sem_pix(self) -> None:
        """Teste 5 e 6: Com PIX (painel 3 existe) e Sem PIX (painel 3 ausente)."""
        # Com PIX
        lowers_com_pix = criar_lowers_da_liturgia(liturgia_exemplo(), chave_pix="123456")
        pix = next((l for l in lowers_com_pix if l.painel == 3), None)
        self.assertIsNotNone(pix)
        self.assertEqual(pix.info, "123456")

        # Sem PIX (vazio ou apenas espaços)
        lowers_sem_pix = criar_lowers_da_liturgia(liturgia_exemplo(), chave_pix="   ")
        self.assertIsNone(next((l for l in lowers_sem_pix if l.painel == 3), None))

    def test_gera_e_valida_json_dos_lowers(self) -> None:
        lowers = criar_lowers_da_liturgia(
            liturgia_exemplo(),
            celebrante="Pe. João",
            chave_pix="pix@example.com",
            preces="ouvi-nos, Senhor",
        )
        dados = gerar_configuracao_importacao(lowers)

        self.assertEqual(dados["alt-2-info-5"], "R. ouvi-nos, Senhor")
        self.assertEqual(dados["alt-3-info"], "pix@example.com")

        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "lowers.json"
            resultado = gerar_e_validar_json_dos_lowers(lowers, caminho)

            self.assertTrue(resultado.sucesso)
            self.assertEqual(json.loads(caminho.read_text(encoding="utf-8"))["alt-3-info"], "pix@example.com")

    def test_gera_e_valida_json_sem_pix(self) -> None:
        """Teste 10: JSON válido sem PIX não quebra na validação e limpa o painel 3."""
        lowers = criar_lowers_da_liturgia(liturgia_exemplo(), chave_pix="")
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "lowers_sem_pix.json"
            resultado = gerar_e_validar_json_dos_lowers(lowers, caminho)

            self.assertTrue(resultado.sucesso)
            dados = json.loads(caminho.read_text(encoding="utf-8"))
            self.assertEqual(dados["alt-3-name"], "")
            self.assertEqual(dados["alt-3-info"], "")


if __name__ == "__main__":
    unittest.main()
