-- Índices recomendados para la práctica 24 (Postgres)
CREATE INDEX IF NOT EXISTS ix_flower_equipment_name ON flower_equipment (name);
CREATE INDEX IF NOT EXISTS ix_flower_reservations_equip_timeslot ON flower_reservations (equipment_id, time_slot);
CREATE INDEX IF NOT EXISTS ix_flower_reservations_timeslot ON flower_reservations (time_slot);
