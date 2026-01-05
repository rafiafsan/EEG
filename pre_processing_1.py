from mne import set_bipolar_reference
from mne.io import read_raw
from mne.preprocessing import ICA
from pipeline.datasets import get_erpcore

raw_file = "C:\\Users\\HP ZBOOK\\Desktop\\EEG\\DA0010A4_19_CHANNEL.set"
raw = read_raw(raw_file, preload=True)
# print(raw.info)

# print(raw.get_data())
# print(raw.get_data().shape)


# import mne
# mne.viz.set_browser_backend('matplotlib')
# _ = raw.plot(start=5.0, duration=1.0)

raw.plot(n_channels=10, scalings='auto')
