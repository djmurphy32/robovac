"""eufy Clean L60 Hybrid SES (T2278)"""
import base64
import binascii
import logging
from homeassistant.components.vacuum import (VacuumEntityFeature, VacuumActivity)
from .base import RoboVacEntityFeature, RobovacCommand, RobovacModelDetails

_LOGGER = logging.getLogger(__name__)


class T2278(RobovacModelDetails):
    homeassistant_features = (
        VacuumEntityFeature.CLEAN_SPOT
        | VacuumEntityFeature.FAN_SPEED
        | VacuumEntityFeature.LOCATE
        | VacuumEntityFeature.PAUSE
        | VacuumEntityFeature.RETURN_HOME
        | VacuumEntityFeature.SEND_COMMAND
        | VacuumEntityFeature.START
        | VacuumEntityFeature.STATE
        | VacuumEntityFeature.STOP
    )
    robovac_features = (
        RoboVacEntityFeature.CLEANING_TIME
        | RoboVacEntityFeature.CLEANING_AREA
        | RoboVacEntityFeature.DO_NOT_DISTURB
        | RoboVacEntityFeature.AUTO_RETURN
        | RoboVacEntityFeature.ROOM
        | RoboVacEntityFeature.ZONE
        | RoboVacEntityFeature.BOOST_IQ
        | RoboVacEntityFeature.MAP
    )
    commands = {
        RobovacCommand.MODE: {
            "code": 152,
            "values": {
                "standby": "AA==",
                "pause": "AggN",
                "stop": "AggG",
                "return": "AggG",
                "auto": "BBoCCAE=",
                "vacuum_and_mop": "AggB",
                "nosweep": "AggO",
                "AA==": "standby",
                "AggB": "vacuum_and_mop",
                "AggN": "pause",
                "AggG": "stop",
                "BBoCCAE=": "auto",
                "AggO": "nosweep"
            },
        },
        RobovacCommand.START_PAUSE: {  # via mode command
            "code": 152,
            "values": {
                "pause": "AggN",
            },
        },
        RobovacCommand.RETURN_HOME: {  # via mode command
            "code": 152,
            "values": {
                "return": "AggG",
            },
        },
        RobovacCommand.STATUS: {  # works
            "code": 153,
            "values": {
                "AA==": "Standby",
                "AggB": "Paused",
                "AhAB": "Sleeping",
                "BBADGgA=": "Charging",
                "BBAHQgA=": "Heading Home",
                "BgoAEAUyAA==": "Cleaning",
                "BgoAEAVSAA==": "Positioning",
                "BhADGgIIAQ==": "Completed",
                "CAoAEAUyAggB": "Paused",
                "CAoCCAEQBTIA": "Room Cleaning",
                "CAoCCAEQBVIA": "Room Positioning",
                "CAoCCAEQB0IA": "Room Heading Home",  # mid-clean, then resumes
                "CAoCCAIQBTIA": "Zone Cleaning",
                "CAoCCAIQBVIA": "Zone Positioning",
                "CgoCCAEQBTICCAE=": "Room Paused",
                "CgoCCAIQBTICCAE=": "Zone Paused",
            },
        },

        RobovacCommand.FAN_SPEED: {
            "code": 158,
            "values": {
                "quiet": "Quiet",
                "standard": "Standard",
                "turbo": "Turbo",
                "max": "Max",
            },
        },

        RobovacCommand.LOCATE: {
            "code": 160,
            "values": {
                "locate": "true",
            }
        },
        RobovacCommand.BATTERY: {
            "code": 163,
        },
        RobovacCommand.ERROR: {
            # DPS 177 — ErrorCode (error_code.proto), same schema and code
            # table as the T2277 (L60 SES). Confirmed on a T2278: lifting the
            # robot pushes code 7002 ("Robot suspended") in field_3/field_10,
            # and an empty message (timestamp only) when it clears.
            # Decoded by decode_dps() via proto_decode.decode_error_code().
            "code": 177,
        },
        RobovacCommand.ACTIVE_ERRORS: {
            # DPS 178 — ErrorCode with packed field_2 codes. On a T2278 this
            # also carries prompts, e.g. code 31 ("Positioning successful").
            # Decoded by decode_dps() via proto_decode.decode_error_code().
            "code": 178,
        },
    }

    activity_mapping = {
        "Cleaning": VacuumActivity.CLEANING,
        "Charging": VacuumActivity.DOCKED,
        "Completed": VacuumActivity.DOCKED,
        "Heading Home": VacuumActivity.RETURNING,
        "Paused": VacuumActivity.PAUSED,
        "Positioning": VacuumActivity.CLEANING,
        "Room Cleaning": VacuumActivity.CLEANING,
        "Room Heading Home": VacuumActivity.RETURNING,
        "Room Paused": VacuumActivity.PAUSED,
        "Room Positioning": VacuumActivity.CLEANING,
        "Sleeping": VacuumActivity.IDLE,
        "Standby": VacuumActivity.IDLE,
        "Zone Cleaning": VacuumActivity.CLEANING,
        "Zone Paused": VacuumActivity.PAUSED,
        "Zone Positioning": VacuumActivity.CLEANING,
    }

    @classmethod
    def decode_dps(cls, dps_code: int, raw_b64: str) -> str | None:
        """Decode protobuf error DPS values. Returns None to fall back to lookup table."""
        from custom_components.robovac.proto_decode import decode_error_code

        try:
            if dps_code in (177, 178):
                # The integration writes sentinels such as "CONNECTION_FAILED"
                # into the error DPS on connection loss. Lenient base64 decoding
                # would turn those into a bogus code, so require strict base64
                # and let anything else fall through to the error lookup.
                base64.b64decode(raw_b64, validate=True)
                return decode_error_code(raw_b64)
        except binascii.Error:
            return None
        except Exception as exc:
            _LOGGER.warning("proto_decode failed for DPS %d value %r: %s", dps_code, raw_b64, exc)
        return None
