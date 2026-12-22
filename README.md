# Tímový Projekt 2026/2027 - PySDR

Dostupné digitálne modulácie:
- BPSK
- QPSK

Program bere dva argumenty
- Eb/N0 alebo SNR v decibeloch
- počet modulačných stavov (2 alebo 4)

Zdroj: https://www.pysdr.org/

Kontrolný hash SHA-256 pre priečinok "Programs":

b6747064b2a6dd95ce21899cbfa4a60ed8980b4819014b7a4fce0d849a599fb2

## Ako spustiť main.py:
```bash
python3 main.py S M
```
S - SNR v dB
M - počet modulačných symbolov (2 alebo 4)

## Vzor výstupu programu main.py
![picture](./Obrazy/Output_1_QPSK.png)

## Vzor výstupu programu sdr.py
RTL SDR dongle: https://www.neven.sk/p/hqxrtek-1ppm-tcxo-rtl-sdr-usb-prijimac
Anténa: https://www.neven.sk/p/teleskopicka-antena-sma-m-40mhz-6ghz
![picture](./Obrazy/Output_SDR.png)

## Vzor výstupu programu QT.py
![picture](./Obrazy/Output_QT.png)
