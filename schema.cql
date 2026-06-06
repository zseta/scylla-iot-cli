CREATE KEYSPACE IF NOT EXISTS iot_keyspace;

CREATE TABLE IF NOT EXISTS iot_keyspace.temperatures (
    device_id text,
    ts timestamp,
    temp float,
    PRIMARY KEY (device_id, ts)
) WITH CLUSTERING ORDER BY (ts DESC);
