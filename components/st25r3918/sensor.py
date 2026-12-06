import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import sensor
from esphome.const import (
    UNIT_HOUR,
    UNIT_PERCENT,
    ICON_TIMER,
    STATE_CLASS_TOTAL_INCREASING,
    STATE_CLASS_MEASUREMENT,
)
from . import ST25R3918Component, st25r3918_ns

DEPENDENCIES = ["st25r3918"]

CONF_USAGE_TIME = "usage_time"
CONF_SCENT_REMAINING = "scent_remaining"
CONF_USAGE_TIME_BAY1 = "usage_time_bay1"
CONF_USAGE_TIME_BAY2 = "usage_time_bay2"
CONF_SCENT_REMAINING_BAY1 = "scent_remaining_bay1"
CONF_SCENT_REMAINING_BAY2 = "scent_remaining_bay2"
CONF_ST25R3918_ID = "st25r3918_id"


def _usage_schema():
    return sensor.sensor_schema(
        unit_of_measurement=UNIT_HOUR,
        icon=ICON_TIMER,
        accuracy_decimals=1,
        state_class=STATE_CLASS_TOTAL_INCREASING,
    )


def _remaining_schema():
    return sensor.sensor_schema(
        unit_of_measurement=UNIT_PERCENT,
        icon="mdi:bottle-tonic-outline",
        accuracy_decimals=0,
        state_class=STATE_CLASS_MEASUREMENT,
    )


CONFIG_SCHEMA = cv.Schema(
    {
        cv.GenerateID(CONF_ST25R3918_ID): cv.use_id(ST25R3918Component),
        cv.Optional(CONF_USAGE_TIME): _usage_schema(),
        cv.Optional(CONF_SCENT_REMAINING): _remaining_schema(),
        cv.Optional(CONF_USAGE_TIME_BAY1): _usage_schema(),
        cv.Optional(CONF_USAGE_TIME_BAY2): _usage_schema(),
        cv.Optional(CONF_SCENT_REMAINING_BAY1): _remaining_schema(),
        cv.Optional(CONF_SCENT_REMAINING_BAY2): _remaining_schema(),
    }
)


async def to_code(config):
    parent = await cg.get_variable(config[CONF_ST25R3918_ID])

    if CONF_USAGE_TIME in config:
        cg.add(parent.set_usage_time_sensor(await sensor.new_sensor(config[CONF_USAGE_TIME])))

    if CONF_SCENT_REMAINING in config:
        cg.add(parent.set_scent_remaining_sensor(await sensor.new_sensor(config[CONF_SCENT_REMAINING])))

    for key, bay in [(CONF_USAGE_TIME_BAY1, 0), (CONF_USAGE_TIME_BAY2, 1)]:
        if key in config:
            cg.add(parent.set_usage_time_bay_sensor(bay, await sensor.new_sensor(config[key])))
    for key, bay in [(CONF_SCENT_REMAINING_BAY1, 0), (CONF_SCENT_REMAINING_BAY2, 1)]:
        if key in config:
            cg.add(parent.set_scent_remaining_bay_sensor(bay, await sensor.new_sensor(config[key])))