from stellar_emulator.tracks import load_track

FAKE_TRACK = "# header\n" * 11 + (
    "#  star_age  star_mass  log_L\n"
    "   1.0E+05   1.0        0.5\n"
    "   4.6E+09   1.0        0.0\n"
)

def test_load_track_reads_names_and_values(tmp_path):
    path = tmp_path / "fake.track.eep"
    path.write_text(FAKE_TRACK)

    track = load_track(path)

    assert list(track.columns) == ["star_age", "star_mass", "log_L"]
    assert len(track) == 2
    assert track["star_age"].iloc[1] == 4.6e9
