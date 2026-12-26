from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional


class HoReCaTrackStage(str, Enum):
    ORIENTATION = "orientare_si_igiena"
    DISH_AND_PREP = "spalatorie_si_pregatire"
    DINING_SUPPORT = "sala_si_servire_asistata"
    LINE_APPRENTICE = "ucenic_bucatarie_horeca"
    SHIFT_MENTOR = "mentor_de_tura"


@dataclass
class Volunteer:
    volunteer_id: str
    name: str
    stage: HoReCaTrackStage = HoReCaTrackStage.ORIENTATION
    completed_hours: float = 0.0
    shifts_completed: int = 0
    hygiene_certified: bool = False
    active_today: bool = False
    assigned_role: Optional[str] = None
    notes: List[str] = field(default_factory=list)

    def advance_stage_if_eligible(self) -> Optional[HoReCaTrackStage]:
        """Promovare bazată pe ore cumulate și certificare de igienă (HACCP/SSM)."""
        if not self.hygiene_certified:
            return None

        previous = self.stage
        if self.completed_hours >= 120:
            self.stage = HoReCaTrackStage.SHIFT_MENTOR
        elif self.completed_hours >= 60:
            self.stage = HoReCaTrackStage.LINE_APPRENTICE
        elif self.completed_hours >= 20:
            self.stage = HoReCaTrackStage.DINING_SUPPORT
        elif self.completed_hours >= 0.5:
            self.stage = HoReCaTrackStage.DISH_AND_PREP

        return self.stage if self.stage != previous else None


@dataclass
class ShiftSlot:
    role: str
    capacity: int
    min_stage: HoReCaTrackStage
    requires_hygiene_cert: bool = False
    assigned_ids: List[str] = field(default_factory=list)

    @property
    def open_spots(self) -> int:
        return max(0, self.capacity - len(self.assigned_ids))


@dataclass
class TableContribution:
    table_id: int
    suggested_meal_cost: float
    cash_donation: float = 0.0
    volunteer_minutes_pledged: int = 0
    anonymous_dignity_mode: bool = True
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    @property
    def deficit_covered_by_pool(self) -> float:
        gap = self.suggested_meal_cost - self.cash_donation
        return round(max(0.0, gap), 2)

    @property
    def surplus_to_pool(self) -> float:
        surplus = self.cash_donation - self.suggested_meal_cost
        return round(max(0.0, surplus), 2)


class SoulKitchenCoordinator:
    """Coordonator open-source pentru mese cu demnitate, voluntariat și recalificare HoReCa."""

    STAGE_ORDER = [
        HoReCaTrackStage.ORIENTATION,
        HoReCaTrackStage.DISH_AND_PREP,
        HoReCaTrackStage.DINING_SUPPORT,
        HoReCaTrackStage.LINE_APPRENTICE,
        HoReCaTrackStage.SHIFT_MENTOR,
    ]

    def __init__(self, name: str = "SoulKitchen-OS", community_pool: float = 0.0) -> None:
        self.name = name
        self.community_pool = round(community_pool, 2)
        self.volunteers: Dict[str, Volunteer] = {}
        self.contributions: List[TableContribution] = []

    def register_volunteer(self, volunteer: Volunteer) -> None:
        self.volunteers[volunteer.volunteer_id] = volunteer

    def _stage_rank(self, stage: HoReCaTrackStage) -> int:
        return self.STAGE_ORDER.index(stage)

    def build_default_shifts(self) -> List[ShiftSlot]:
        return [
            ShiftSlot("Acolit vase / 30 min reset", capacity=4, min_stage=HoReCaTrackStage.ORIENTATION),
            ShiftSlot("Pregătire legume / mise-en-place", capacity=3, min_stage=HoReCaTrackStage.DISH_AND_PREP, requires_hygiene_cert=True),
            ShiftSlot("Sală / apă, pâine, demnitate", capacity=3, min_stage=HoReCaTrackStage.DINING_SUPPORT),
            ShiftSlot("Linie caldă (ucenic HoReCa)", capacity=2, min_stage=HoReCaTrackStage.LINE_APPRENTICE, requires_hygiene_cert=True),
            ShiftSlot("Coordonator tură / mentor", capacity=1, min_stage=HoReCaTrackStage.SHIFT_MENTOR, requires_hygiene_cert=True),
        ]

    def distribute_volunteers(self, shifts: Optional[List[ShiftSlot]] = None) -> List[ShiftSlot]:
        """Distribuie voluntarii echilibrat, prioritizând stagii de recalificare și certificările."""
        slots = shifts if shifts is not None else self.build_default_shifts()

        # Sortăm: cei cu certificare și ore mai puține în stagiul curent au prioritate la formare
        candidates = sorted(
            self.volunteers.values(),
            key=lambda v: (not v.hygiene_certified, v.completed_hours, v.name),
        )

        for vol in candidates:
            if vol.active_today:
                continue
            for slot in slots:
                if slot.open_spots <= 0:
                    continue
                if slot.requires_hygiene_cert and not vol.hygiene_certified:
                    continue
                if self._stage_rank(vol.stage) < self._stage_rank(slot.min_stage):
                    continue
                slot.assigned_ids.append(vol.volunteer_id)
                vol.active_today = True
                vol.assigned_role = slot.role
                break

        return slots

    def record_shift_completion(self, volunteer_id: str, hours: float) -> Dict[str, object]:
        vol = self.volunteers[volunteer_id]
        vol.completed_hours = round(vol.completed_hours + hours, 2)
        vol.shifts_completed += 1
        promoted_to = vol.advance_stage_if_eligible()
        vol.active_today = False
        note = f"+{hours}h pe rolul {vol.assigned_role or 'nespecificat'}"
        vol.notes.append(note)
        return {
            "volunteer_id": vol.volunteer_id,
            "total_hours": vol.completed_hours,
            "promoted_to": promoted_to.value if promoted_to else None,
            "ready_for_horeca_reference": vol.completed_hours >= 60 and vol.hygiene_certified,
        }

    def settle_table(self, contribution: TableContribution) -> Dict[str, object]:
        """Calculează nota de plată fără etichete sociale vizibile la masă."""
        self.contributions.append(contribution)
        surplus = contribution.surplus_to_pool
        deficit = contribution.deficit_covered_by_pool

        self.community_pool = round(self.community_pool + surplus, 2)
        covered_from_pool = min(self.community_pool, deficit)
        self.community_pool = round(self.community_pool - covered_from_pool, 2)
        uncovered_gap = round(deficit - covered_from_pool, 2)

        receipt_lines = [
            "Minim: 0. Donație sugerată.",
            "Plătește cât poți sau oferă-te voluntar 30 de minute.",
        ]
        if contribution.volunteer_minutes_pledged > 0:
            receipt_lines.append(f"Contribuție timp înregistrată: {contribution.volunteer_minutes_pledged} min.")

        return {
            "table_id": contribution.table_id,
            "displayed_total": 0.0 if contribution.anonymous_dignity_mode else contribution.suggested_meal_cost,
            "receipt_lines": receipt_lines,
            "pool_surplus_added": surplus,
            "covered_from_pool": covered_from_pool,
            "uncovered_gap": uncovered_gap,
            "community_pool_remaining": self.community_pool,
        }

    def export_training_ledger(self) -> List[Dict[str, object]]:
        """Pregătește un rezumat exportabil (JSON/CSV) pentru recomandări de angajare HoReCa."""
        report = []
        for vol in self.volunteers.values():
            report.append(
                {
                    "id": vol.volunteer_id,
                    "name": vol.name,
                    "stage": vol.stage.value,
                    "hours": vol.completed_hours,
                    "shifts": vol.shifts_completed,
                    "hygiene_certified": vol.hygiene_certified,
                    "reference_ready": vol.completed_hours >= 60 and vol.hygiene_certified,
                }
            )
        return report


if __name__ == "__main__":
    engine = SoulKitchenCoordinator(name="Cluj-Dignity-Kitchen", community_pool=120.0)

    engine.register_volunteer(Volunteer("V1", "Elena", hygiene_certified=True, completed_hours=64.0))
    engine.register_volunteer(Volunteer("V2", "Radu", hygiene_certified=True, completed_hours=22.0))
    engine.register_volunteer(Volunteer("V3", "Masa-7-Guest", hygiene_certified=False, completed_hours=0.5))

    shifts = engine.distribute_volunteers()
    for s in shifts:
        print(f"{s.role}: {s.assigned_ids} (locuri libere: {s.open_spots})")

    print("Nota masa 7:", engine.settle_table(TableContribution(table_id=7, suggested_meal_cost=45.0, cash_donation=0.0, volunteer_minutes_pledged=30)))
    print("Nota masa 2:", engine.settle_table(TableContribution(table_id=2, suggested_meal_cost=45.0, cash_donation=90.0)))
    print("Recalificare:", engine.record_shift_completion("V2", 4.0))
    print("Export HoReCa:", engine.export_training_ledger())
