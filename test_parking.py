"""Unit test cho PHẦN B (REQ-06 đến REQ-12): lớp ParkingLot có state."""
from datetime import datetime, timedelta
import pytest
from parking_app import ParkingLot

T_IN = datetime(2026, 12, 8, 8, 0)
CAR_A, CAR_B, CAR_C = "59A-11111", "59A-22222", "59A-33333"

class ParkingCase:
    def setup_method(self):
        self.lot = ParkingLot(2)
    def teardown_method(self):
        self.lot.inside.clear()

class TestReq06CanEnter(ParkingCase):
    def test_positive_valid_plate_without_debt_can_enter(self):
        assert self.lot.can_enter(CAR_A) is True
    def test_negative_blacklisted_plate_cannot_enter(self):
        self.lot.blacklist.add(CAR_A)
        assert self.lot.can_enter(CAR_A) is False
    def test_negative_invalid_plate_check_in_raises_not_allowed(self):
        with pytest.raises(ValueError, match="NOT_ALLOWED"):
            self.lot.check_in("59a-11111", "CAR", T_IN)
    @pytest.mark.parametrize("debt, expected", [(99_999, True), (100_000, False), (100_001, False)])
    def test_edge_debt_around_100000(self, debt, expected):
        self.lot.debts[CAR_A] = debt
        assert self.lot.can_enter(CAR_A) is expected
    def test_edge_not_allowed_is_checked_before_vehicle_type(self):
        with pytest.raises(ValueError, match="NOT_ALLOWED"):
            self.lot.check_in("59a-11111", "BUS", T_IN)

class TestReq07CheckIn(ParkingCase):
    def test_positive_check_in_increases_occupied(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        assert self.lot.occupied == 1
    def test_positive_check_in_records_vehicle(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        assert self.lot.inside == {CAR_A: ("CAR", T_IN)}
    def test_edge_last_free_slot_accepts_car(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        self.lot.check_in(CAR_B, "MOTORBIKE", T_IN)
        assert self.lot.occupied == self.lot.capacity

class TestReq08LotFull(ParkingCase):
    def setup_method(self):
        super().setup_method()
        self.lot.check_in(CAR_A, "CAR", T_IN)
        self.lot.check_in(CAR_B, "CAR", T_IN)
    def test_negative_full_lot_raises_lot_full(self):
        with pytest.raises(ValueError, match="LOT_FULL"):
            self.lot.check_in(CAR_C, "CAR", T_IN)
    def test_negative_full_lot_keeps_state(self):
        with pytest.raises(ValueError):
            self.lot.check_in(CAR_C, "CAR", T_IN)
        assert self.lot.occupied == 2
        assert CAR_C not in self.lot.inside

class TestReq09AlreadyInside(ParkingCase):
    def setup_method(self):
        super().setup_method()
        self.lot.check_in(CAR_A, "CAR", T_IN)
    def test_negative_same_plate_raises_already_inside(self):
        with pytest.raises(ValueError, match="ALREADY_INSIDE"):
            self.lot.check_in(CAR_A, "CAR", T_IN)
    def test_negative_same_plate_keeps_occupied(self):
        with pytest.raises(ValueError):
            self.lot.check_in(CAR_A, "CAR", T_IN)
        assert self.lot.occupied == 1
    def test_edge_other_plate_still_can_enter(self):
        self.lot.check_in(CAR_B, "CAR", T_IN)
        assert self.lot.occupied == 2

class TestReq10CheckOut(ParkingCase):
    def setup_method(self):
        super().setup_method()
        self.lot.check_in(CAR_A, "CAR", T_IN)
    def test_positive_check_out_returns_fee(self):
        assert self.lot.check_out(CAR_A, T_IN + timedelta(hours=3)) == 30_000
    def test_positive_check_out_frees_slot(self):
        self.lot.check_out(CAR_A, T_IN + timedelta(hours=3))
        assert self.lot.occupied == 0
        assert CAR_A not in self.lot.inside
    def test_positive_revenue_accumulates(self):
        self.lot.check_in(CAR_B, "MOTORBIKE", T_IN)
        self.lot.check_out(CAR_A, T_IN + timedelta(hours=1))
        self.lot.check_out(CAR_B, T_IN + timedelta(hours=1))
        assert self.lot.revenue == 25_000
    def test_edge_check_out_same_minute_costs_minimum(self):
        assert self.lot.check_out(CAR_A, T_IN) == 20_000
    def test_negative_invalid_time_keeps_state(self):
        with pytest.raises(ValueError, match="INVALID_TIME"):
            self.lot.check_out(CAR_A, T_IN - timedelta(minutes=5))
        assert CAR_A in self.lot.inside
        assert (self.lot.occupied, self.lot.revenue) == (1, 0)

class TestReq11NotInside(ParkingCase):
    def test_negative_unknown_plate_raises_not_inside(self):
        with pytest.raises(ValueError, match="NOT_INSIDE"):
            self.lot.check_out(CAR_A, T_IN)
    def test_negative_second_check_out_raises(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        self.lot.check_out(CAR_A, T_IN + timedelta(hours=1))
        with pytest.raises(ValueError, match="NOT_INSIDE"):
            self.lot.check_out(CAR_A, T_IN + timedelta(hours=2))

class TestReq12LostTicket(ParkingCase):
    def test_positive_lost_ticket_adds_50000_to_fee(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        assert self.lot.check_out(CAR_A, T_IN + timedelta(minutes=30), lost_ticket=True) == 70_000
    def test_positive_lost_ticket_adds_50000_to_revenue(self):
        self.lot.check_in(CAR_A, "CAR", T_IN)
        self.lot.check_out(CAR_A, T_IN + timedelta(minutes=30), lost_ticket=True)
        assert self.lot.revenue == 70_000
    def test_edge_motorbike_lost_ticket(self):
        self.lot.check_in(CAR_A, "MOTORBIKE", T_IN)
        assert self.lot.check_out(CAR_A, T_IN + timedelta(hours=1), lost_ticket=True) == 55_000
