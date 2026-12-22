from rtlsdr import RtlSdr
import numpy as np
import datetime
import matplotlib.pyplot as plt
import sys

# SDR config
SAMP_RATE_SDR = 2.048e6 # 2.048 MHz
CENTER_FREQ = 100e6     # Carrier freq
FREQ_CORTN = 60
GAIN = 'auto'

# Procesing
EMPTY_SAMPLES = 2048
INPUT_BUFFER = 1024

# SDR ini
sdr = RtlSdr()
sdr.sample_rate = SAMP_RATE_SDR
sdr.center_freq = CENTER_FREQ
sdr.freq_correction = FREQ_CORTN
sdr.gain = GAIN

def UlozSubor(iq, BUFFER):
    # File save IQ samps
    time_now = str(datetime.datetime.now())
    time_now = time_now.replace(" ", "_")
    time_now = time_now.replace(":", "")
    time_now = time_now.replace(".", "")
    time_now = time_now.replace("-", "")

    f_name = f"iq_sdr_output_{time_now}.txt"

    try:
        f = open(f_name, "x")
    except FileExistsError:
        print("FILE ERROR: File already exists!")

    f.write(f"{'In-phase':<12}\t{'Quadrature':<12}\n")

    for i in range(BUFFER):
        f.write(f"{iq[i].real:12.5f}\t{iq[i].imag:12.5f}\n")

    print(f"Vzorky sa uložili do súboru: {f_name}")
    f.close()

fft_size = 512
num_rows = 500

iq = sdr.read_samples(fft_size*num_rows) # get all the samples we need for the spectrogram
spectrogram = np.zeros((num_rows, fft_size))
for i in range(num_rows):
    spectrogram[i,:] = 10*np.log10(np.abs(np.fft.fftshift(np.fft.fft(iq[i*fft_size:(i+1)*fft_size])))**2)
extent = [(CENTER_FREQ + SAMP_RATE_SDR/-2)/1e6,
            (CENTER_FREQ + SAMP_RATE_SDR/2)/1e6,
            len(iq)/CENTER_FREQ, 0]

if len(sys.argv) > 1 and sys.argv[1] == 's':
    UlozSubor(iq, fft_size*num_rows)

sdr.close()
plt.imshow(spectrogram, aspect='auto', extent=extent)
plt.xlabel("Frequency [MHz]")
plt.ylabel("Time [s]")
plt.show()
