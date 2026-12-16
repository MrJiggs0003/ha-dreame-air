"""Dreame AirPursue PM10 (dreame.airp.u2401).

A different model from the PM10 profile (cvf24a), with different addresses.
Every property here was read on a real u2401 and checked against the
Dreamehome app. Sensors only for now: its controls were confirmed through
another integration, not through this one.

Action 2/3, the cvf24a's power toggle, is resetMessage on the u2401 family
according to Dreame's app plugin (see #8). An integration that sent it for on
and off coincided with this unit dropping off the network until it was
re-paired, so it's blocked.

Air quality level 1 shows as Excellent in the app; no other level has been
seen, so the level is left as a number. The cvf24a addresses 2/10, 5/1-3, 6/5
and 6/6 don't exist on this model.
"""

from . import Profile, Prop, Status

PROFILE = Profile(
    model="dreame.airp.u2401",
    name="AirPursue PM10",
    status=Status.READ_ONLY,
    props=(
        Prop("power", 2, 1),
        Prop("mode", 2, 3, options={0: "smart", 3: "customize", 4: "pet", 5: "comfort"}),
        Prop("fan_speed", 2, 4),
        Prop("humidity", 3, 2),
        Prop("temperature", 3, 3),
        Prop("air_quality_level", 3, 4),
        Prop("pm25", 3, 5),
        Prop("pm10", 3, 6),
        Prop("hcho", 3, 7, scale=0.001),  # reported in µg/m³, shown in mg/m³
        Prop("tvoc", 3, 8),
        Prop("pm1", 3, 10),
        Prop("filter_life", 4, 1),
        Prop("filter_days_left", 4, 2),
        Prop("carbon_filter_life", 4, 3),
        Prop("carbon_filter_days_left", 4, 4),
        Prop("off_timer", 6, 8),
    ),
    unsafe_actions=frozenset({(2, 3)}),
)
