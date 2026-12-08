"""Unit test cho PHẦN A (REQ-01 đến REQ-05): các hàm thuần của EduParking."""
from datetime import datetime, timedelta
import pytest
from parking_app import ParkingLot, is_valid_plate, occupancy_rate, parked_hours, parking_fee

T_IN = datetime(2026, 12, 8, 8, 0)

class TestReq01Plate:
    def test_positive_standard_plate_is_valid(self):
        assert is_valid_plate("59A-12345")
    @pytest.mark.parametrize("plate", ["59a-12345", "5A-12345", "59A-1234", "59A-123456", "59A12345", "", "59AB-12345"])
    def test_negative_wrong_format_is_invalid(self, plate):
        assert not is_valid_plate(plate)
    @pytest.mark.parametrize("plate", ["00A-00000", "99Z-99999"])
    def test_edge_smallest_and_largest_plate_are_valid(self, plate):
        assert is_valid_plate(plate)

class TestReq02ParkedHours:
    @pytest.mark.parametrize("minutes, expected", [(30, 1), (90, 2)])
    def test_positive_hours_are_rounded_up(self, minutes, expected):
        assert parked_hours(T_IN, T_IN + timedelta(minutes=minutes)) == expected
    def test_negative_time_out_before_time_in_raises(self):
        with pytest.raises(ValueError, match="INVALID_TIME"):
            parked_hours(T_IN, T_IN - timedelta(minutes=1))
    @pytest.mark.parametrize("minutes, expected", [(0, 1), (59, 1), (60, 1), (61, 2), (120, 2)])
    def test_edge_minutes_around_one_hour(self, minutes, expected):
        assert parked_hours(T_IN, T_IN + timedelta(minutes=minutes)) == expected

class TestReq03MotorbikeFee:
    @pytest.mark.parametrize("hours, expected", [(1, 5_000), (6, 9_000)])
    def test_positive_motorbike_fee(self, hours, expected):
        assert parking_fee("MOTORBIKE", hours) == expected
    @pytest.mark.parametrize("hours", [0, -1])
    def test_negative_hours_below_one_raises(self, hours):
        with pytest.raises(ValueError, match="INVALID_HOURS"):
            parking_fee("MOTORBIKE", hours)
    @pytest.mark.parametrize("hours, expected", [(4, 5_000), (5, 7_000), (16, 29_000), (17, 30_000), (30, 30_000)])
    def test_edge_motorbike_package_and_cap(self, hours, expected):
        assert parking_fee("MOTORBIKE", hours) == expected

class TestReq04CarFee:
    @pytest.mark.parametrize("hours, expected", [(1, 20_000), (5, 50_000)])
    def test_positive_car_fee(self, hours, expected):
        assert parking_fee("CAR", hours) == expected
    def test_negative_unknown_vehicle_fee_raises(self):
        with pytest.raises(ValueError, match="INVALID_VEHICLE"):
            parking_fee("TRUCK", 1)
    def test_negative_unknown_vehicle_check_in_raises(self):
        lot = ParkingLot(2)
        with pytest.raises(ValueError, match="INVALID_VEHICLE"):
            lot.check_in("59A-12345", "BUS", T_IN)
    @pytest.mark.parametrize("hours, expected", [(2, 20_000), (3, 30_000), (19, 190_000), (20, 200_000), (21, 200_000)])
    def test_edge_car_package_and_cap(self, hours, expected):
        assert parking_fee("CAR", hours) == expected

class TestReq05Occupancy:
    def test_positive_one_third_is_float(self):
        assert occupancy_rate(1, 3) == pytest.approx(33.3333, abs=1e-4)
    def test_positive_half_full_is_50(self):
        assert occupancy_rate(25, 50) == 50
    @pytest.mark.parametrize("capacity", [0, -5])
    def test_negative_capacity_not_positive_raises(self, capacity):
        with pytest.raises(ValueError, match="INVALID_CAPACITY"):
            occupancy_rate(1, capacity)
    @pytest.mark.parametrize("occupied, capacity, expected", [(0, 10, 0), (10, 10, 100)])
    def test_edge_empty_and_full_lot(self, occupied, capacity, expected):
        assert occupancy_rate(occupied, capacity) == expected
