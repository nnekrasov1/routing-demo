CREATE TABLE route_candidate (
 id SERIAL PRIMARY KEY,
 route_code TEXT NOT NULL,
 distance_km NUMERIC NOT NULL,
 estimated_hours NUMERIC NOT NULL,
 cost_units NUMERIC NOT NULL
);
