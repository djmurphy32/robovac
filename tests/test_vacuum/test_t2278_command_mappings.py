"""Tests for T2278 command mappings and DPS codes."""

import pytest
from unittest.mock import patch

from homeassistant.components.vacuum import VacuumActivity

from custom_components.robovac.robovac import RoboVac
from custom_components.robovac.vacuums.base import RobovacCommand


@pytest.fixture
def mock_t2278_robovac() -> RoboVac:
    """Create a mock T2278 RoboVac instance for testing."""
    with patch("custom_components.robovac.robovac.TuyaDevice.__init__", return_value=None):
        robovac = RoboVac(
            model_code="T2278",
            device_id="test_id",
            host="192.168.1.100",
            local_key="test_key",
        )
        return robovac


class TestT2278DpsCodes:
    """Test T2278 DPS code mappings."""

    def test_dps_codes(self, mock_t2278_robovac: RoboVac) -> None:
        """Test that T2278 has the correct DPS codes."""
        dps_codes = mock_t2278_robovac.getDpsCodes()

        assert dps_codes["MODE"] == "152"
        assert dps_codes["STATUS"] == "153"
        assert dps_codes["START_PAUSE"] == "152"
        assert dps_codes["RETURN_HOME"] == "152"
        assert dps_codes["FAN_SPEED"] == "158"
        assert dps_codes["LOCATE"] == "160"
        assert dps_codes["BATTERY_LEVEL"] == "163"
        assert dps_codes["ERROR_CODE"] == "177"
        assert dps_codes["ACTIVE_ERRORS"] == "178"


class TestT2278ModeCommand:
    """Test T2278 MODE command value mappings."""

    def test_mode_command_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 MODE command value mappings."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "standby") == "AA=="
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "pause") == "AggN"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "stop") == "AggG"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "return") == "AggG"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "auto") == "BBoCCAE="
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "nosweep") == "AggO"

    def test_mode_unknown_returns_as_is(self, mock_t2278_robovac: RoboVac) -> None:
        """Test unknown MODE value returns as-is."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.MODE, "unknown") == "unknown"


class TestT2278StatusCommand:
    """Test T2278 STATUS command value mappings."""

    def test_status_human_readable_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 STATUS command returns human-readable values."""
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "AA==") == "Standby"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "AggB") == "Paused"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "AhAB") == "Sleeping"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "BBADGgA=") == "Charging"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "BBAHQgA=") == "Heading Home"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "BgoAEAUyAA==") == "Cleaning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "BgoAEAVSAA==") == "Positioning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "BhADGgIIAQ==") == "Completed"

    def test_status_room_cleaning_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 room cleaning status values."""
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAEQBTIA") == "Room Cleaning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAEQBVIA") == "Room Positioning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CgoCCAEQBTICCAE=") == "Room Paused"

    def test_status_zone_cleaning_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 zone cleaning status values."""
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAIQBTIA") == "Zone Cleaning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAIQBVIA") == "Zone Positioning"
        assert mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CgoCCAIQBTICCAE=") == "Zone Paused"


class TestT2278FanSpeedCommand:
    """Test T2278 FAN_SPEED command value mappings."""

    def test_fan_speed_command_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 FAN_SPEED value mapping."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.FAN_SPEED, "quiet") == "Quiet"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.FAN_SPEED, "standard") == "Standard"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.FAN_SPEED, "turbo") == "Turbo"
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.FAN_SPEED, "max") == "Max"

    def test_fan_speed_unknown_returns_as_is(self, mock_t2278_robovac: RoboVac) -> None:
        """Test unknown FAN_SPEED value returns as-is."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.FAN_SPEED, "unknown") == "unknown"


class TestT2278LocateCommand:
    """Test T2278 LOCATE command value mappings."""

    def test_locate_command_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 LOCATE value mapping."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.LOCATE, "locate") == "true"

    def test_locate_unknown_returns_as_is(self, mock_t2278_robovac: RoboVac) -> None:
        """Test unknown LOCATE value returns as-is."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.LOCATE, "unknown") == "unknown"


class TestT2278ReturnHomeCommand:
    """Test T2278 RETURN_HOME command value mappings."""

    def test_return_home_command_values(self, mock_t2278_robovac: RoboVac) -> None:
        """Test T2278 RETURN_HOME value mapping."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.RETURN_HOME, "return") == "AggG"

    def test_return_home_unknown_returns_as_is(self, mock_t2278_robovac: RoboVac) -> None:
        """Test unknown RETURN_HOME value returns as-is."""
        assert mock_t2278_robovac.getRoboVacCommandValue(RobovacCommand.RETURN_HOME, "unknown") == "unknown"


class TestT2278CommandCodes:
    """Test T2278 command code definitions."""

    def test_command_codes(self, mock_t2278_robovac: RoboVac) -> None:
        """Test that T2278 command codes are correctly defined on model."""
        commands = mock_t2278_robovac.model_details.commands

        assert commands[RobovacCommand.MODE]["code"] == 152
        assert commands[RobovacCommand.START_PAUSE]["code"] == 152
        assert commands[RobovacCommand.STATUS]["code"] == 153
        assert commands[RobovacCommand.RETURN_HOME]["code"] == 152
        assert commands[RobovacCommand.FAN_SPEED]["code"] == 158
        assert commands[RobovacCommand.LOCATE]["code"] == 160
        assert commands[RobovacCommand.BATTERY]["code"] == 163
        assert commands[RobovacCommand.ERROR]["code"] == 177
        assert commands[RobovacCommand.ACTIVE_ERRORS]["code"] == 178


class TestT2278ActivityMapping:
    """Test T2278 activity mapping for Home Assistant integration."""

    def test_activity_mapping_exists(self, mock_t2278_robovac: RoboVac) -> None:
        """Test that T2278 has activity_mapping defined."""
        assert hasattr(mock_t2278_robovac.model_details, "activity_mapping")
        assert mock_t2278_robovac.model_details.activity_mapping is not None

    def test_activity_mapping_cleaning_states(self, mock_t2278_robovac: RoboVac) -> None:
        """Test cleaning states map to VacuumActivity.CLEANING."""
        mapping = mock_t2278_robovac.model_details.activity_mapping
        assert mapping["Cleaning"] == VacuumActivity.CLEANING
        assert mapping["Positioning"] == VacuumActivity.CLEANING
        assert mapping["Room Cleaning"] == VacuumActivity.CLEANING
        assert mapping["Room Positioning"] == VacuumActivity.CLEANING
        assert mapping["Zone Cleaning"] == VacuumActivity.CLEANING
        assert mapping["Zone Positioning"] == VacuumActivity.CLEANING

    def test_activity_mapping_docked_states(self, mock_t2278_robovac: RoboVac) -> None:
        """Test docked states map to VacuumActivity.DOCKED."""
        mapping = mock_t2278_robovac.model_details.activity_mapping
        assert mapping["Charging"] == VacuumActivity.DOCKED
        assert mapping["Completed"] == VacuumActivity.DOCKED

    def test_activity_mapping_paused_states(self, mock_t2278_robovac: RoboVac) -> None:
        """Test paused states map to VacuumActivity.PAUSED."""
        mapping = mock_t2278_robovac.model_details.activity_mapping
        assert mapping["Paused"] == VacuumActivity.PAUSED
        assert mapping["Room Paused"] == VacuumActivity.PAUSED
        assert mapping["Zone Paused"] == VacuumActivity.PAUSED

    def test_activity_mapping_returning_state(self, mock_t2278_robovac: RoboVac) -> None:
        """Test returning state maps to VacuumActivity.RETURNING."""
        mapping = mock_t2278_robovac.model_details.activity_mapping
        assert mapping["Heading Home"] == VacuumActivity.RETURNING
        assert mapping["Room Heading Home"] == VacuumActivity.RETURNING

    def test_activity_mapping_idle_states(self, mock_t2278_robovac: RoboVac) -> None:
        """Test idle states map to VacuumActivity.IDLE."""
        mapping = mock_t2278_robovac.model_details.activity_mapping
        assert mapping["Sleeping"] == VacuumActivity.IDLE
        assert mapping["Standby"] == VacuumActivity.IDLE


class TestT2278ErrorDecoding:
    """Test T2278 DPS 177/178 error decoding using payloads captured from a real device."""

    # Captured from a T2278 (firmware as of 2026-12) with the robot lifted off the floor.
    ROBOT_SUSPENDED = "FAjM59+6x9rvzgEaAto2UgQSAto2"
    # Captured when the error cleared (timestamp only, empty new_code).
    CLEARED = "DAj69+D6x9rvzgFSAA=="
    # Captured on DPS 178 shortly after a clean started.
    POSITIONING_PROMPT = "DQjT45fbxdrvzgESAR8="
    # Captured on DPS 178 at clean start (timestamp only).
    ACTIVE_ERRORS_EMPTY = "CgjXm9S+w9rvzgE="

    def test_decode_robot_suspended(self) -> None:
        """Lifting the robot reports code 7002 on DPS 177."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(177, self.ROBOT_SUSPENDED) == "Robot suspended"

    @pytest.mark.parametrize(
        ("payload", "expected"),
        [
            ("FAiOsK65u9/vzgEaAsUXUgQSAsUX", "Robot water tank low"),  # 3013
            ("FAiO7Oir8fjvzgEaAqcxUgQSAqcx", "Hair cutting component stuck"),  # 6311
            ("FAiYqeCz3eDvzgEaAoo3UgQSAoo3", "Inaccessible areas not cleaned"),  # 7050
        ],
    )
    def test_decode_captured_codes(self, payload: str, expected: str) -> None:
        """Codes captured on DPS 177 during scheduled cleans."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(177, payload) == expected

    def test_decode_cleared(self) -> None:
        """An empty ErrorCode message decodes to no_error."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(177, self.CLEARED) == "no_error"
        assert T2278.decode_dps(178, self.ACTIVE_ERRORS_EMPTY) == "no_error"

    def test_decode_positioning_prompt(self) -> None:
        """DPS 178 carries prompt code 31."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(178, self.POSITIONING_PROMPT) == "Positioning successful"

    def test_decode_other_dps_falls_back(self) -> None:
        """Non-error DPS return None so the lookup table is used."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(153, "BgoAEAUyAA==") is None

    def test_decode_invalid_payload_returns_none(self) -> None:
        """A non-protobuf value (e.g. CONNECTION_FAILED) falls back instead of raising."""
        from custom_components.robovac.vacuums.T2278 import T2278

        assert T2278.decode_dps(177, "CONNECTION_FAILED") is None

    def test_human_readable_error(self, mock_t2278_robovac: RoboVac) -> None:
        """The RoboVac error lookup goes through decode_dps."""
        assert (
            mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.ERROR, self.ROBOT_SUSPENDED)
            == "Robot suspended"
        )
        assert (
            mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.ERROR, self.CLEARED)
            == "no_error"
        )

    def test_status_still_uses_lookup_table(self, mock_t2278_robovac: RoboVac) -> None:
        """Adding decode_dps must not change STATUS decoding."""
        assert (
            mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAIQBTIA")
            == "Zone Cleaning"
        )

    def test_status_mid_clean_return(self, mock_t2278_robovac: RoboVac) -> None:
        """Returning to the dock part-way through a room clean is recognised."""
        assert (
            mock_t2278_robovac.getRoboVacHumanReadableValue(RobovacCommand.STATUS, "CAoCCAEQB0IA")
            == "Room Heading Home"
        )
