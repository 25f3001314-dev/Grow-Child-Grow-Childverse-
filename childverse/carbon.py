"""How much carbon does one run of this code cause?

SCI = ((E x I) + M) per R, from ISO/IEC 21031:2024.
Energy (E) and grid intensity (I) come from CodeCarbon, which is MIT licensed.
The result is an estimate. See docs/GREEN.md.
"""
LAPTOP_KG, LAPTOP_YEARS = 250, 4          # my assumption for the carbon of making one laptop
SECONDS = LAPTOP_YEARS * 365 * 24 * 3600


def measure(work, repeat=200):
    """Run `work` many times, because one run is too short to measure."""
    import time
    from codecarbon import OfflineEmissionsTracker
    meter = OfflineEmissionsTracker(country_iso_code="IND", output_methods=[], log_level="critical", measure_power_secs=1)
    meter.start()
    t = time.perf_counter()
    for _ in range(repeat):
        work()
    seconds = (time.perf_counter() - t) / repeat
    meter.stop()
    d = meter.final_emissions_data
    energy, intensity = d.energy_consumed / repeat, d.emissions / d.energy_consumed * 1000      # kWh, g per kWh
    making = LAPTOP_KG * 1000 * seconds / SECONDS
    return {"seconds": seconds, "energy_kwh": energy, "grid_g_per_kwh": intensity,
            "making_g": making, "sci_g_per_run": energy * intensity + making, "repeats": repeat}
