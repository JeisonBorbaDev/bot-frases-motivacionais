import json
import unittest
from io import BytesIO
from unittest.mock import patch
from urllib.error import URLError

import bot_frases_motivacionais as bot


class BuscarTests(unittest.TestCase):
    @patch("bot_frases_motivacionais.urlopen")
    def test_formata_frase_da_api(self, urlopen):
        payload = {"content": "Continue avançando.", "author": "Pessoa"}
        urlopen.return_value.__enter__.return_value = BytesIO(
            json.dumps(payload).encode("utf-8")
        )

        frase = bot.buscar()

        self.assertEqual(frase, "Continue avançando. -- Pessoa")
        urlopen.assert_called_once_with(bot.API, timeout=5)

    @patch("bot_frases_motivacionais.urlopen", side_effect=URLError("offline"))
    def test_propaga_erro_de_rede(self, _urlopen):
        with self.assertRaises(URLError):
            bot.buscar()


if __name__ == "__main__":
    unittest.main()
