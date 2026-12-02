INSERT INTO route_candidate(route_code,distance_km,estimated_hours,cost_units)
VALUES ('R1',120,3.0,100),('R2',100,3.5,110);
SELECT * FROM route_candidate;
SELECT route_code, distance_km FROM route_candidate ORDER BY distance_km;
