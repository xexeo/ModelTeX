# Quadro local ModelTeX

Requer Python 3.10+ e Git. A partir do hub, execute `python painel/servidor.py --root D:/GitHub`. Abra [o quadro](http://127.0.0.1:8768/). O endereço é acessível apenas neste computador. Use `--port` para trocar a porta.

O quadro consulta o GitHub a cada minuto enquanto a página estiver aberta, por meio de `git fetch` do hub. A interface relê a cada 20 segundos a fila geral, a fila UML, as reservas e os checkouts locais. A fila representa o `origin/main` do hub. Os checkouts mostram o estado da pasta de cada pacote. Os locks expirados são identificados pela hora UTC.

O painel funciona com o processo local em execução. Após reiniciar o computador, execute novamente o comando acima. Uma falha de rede mantém disponível a última referência publicada conhecida pelo Git local.
