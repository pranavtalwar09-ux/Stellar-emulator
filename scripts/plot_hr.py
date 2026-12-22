from pathlib import Path

import matplotlib.pyplot as plt

from stellar_emulator.tracks import load_track

path = next(Path("data/raw").glob("*/00100M.track.eep"))
track = load_track(path)
life = track.iloc[201:605]  # start of the main sequence to the red giant tip

fig, ax = plt.subplots()
ax.plot(life["log_Teff"], life["log_L"], label="1 solar mass")
ax.scatter(3.761, 0.0, color="orange", zorder=3, label="Sun today")
ax.invert_xaxis()
ax.set_xlabel("log Teff (K)")
ax.set_ylabel("log L (solar luminosities)")
ax.legend()

Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/hr_sun.png", dpi=200)