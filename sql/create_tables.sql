CREATE TABLE claims(
    claims  integer,
    average numeric
);

CREATE TABLE policies(
    policy_id integer PRIMARY KEY,
    claim_count integer,
    exposure numeric,
    area text,
    vehicle_power integer,
    vehicle_age integer,
    driver_age integer,
    bonus_malus integer,
    vehicle_brand text,
    vehicle_gas text,
    density numeric, 
    region text
);
