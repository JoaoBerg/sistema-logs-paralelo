def analisar_log(caminho):

    resultado = {
        "arquivo": caminho,
        "falhas_login": 0,
        "ips": {},
        "comandos_suspeitos": [],
        "bloqueios_firewall": 0
    }


    with open(caminho, "r") as arquivo:

        for linha in arquivo:

            # Detecta tentativa de login falha
            if "Failed password" in linha:

                resultado["falhas_login"] += 1


                partes = linha.split()

                ip = partes[-1]


                if ip in resultado["ips"]:
                    resultado["ips"][ip] += 1

                else:
                    resultado["ips"][ip] = 1



            # Detecta comandos suspeitos

            if "wget" in linha or "curl" in linha:

                resultado["comandos_suspeitos"].append(
                    linha.strip()
                )



            # Detecta bloqueios firewall

            if "BLOCK" in linha:

                resultado["bloqueios_firewall"] += 1



    return resultado