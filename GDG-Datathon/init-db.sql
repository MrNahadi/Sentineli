-- Initialize PostGIS extension and create necessary extensions
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;
CREATE EXTENSION IF NOT EXISTS fuzzystrmatch;
CREATE EXTENSION IF NOT EXISTS postgis_tiger_geocoder;

-- Create schema for geospatial data
CREATE SCHEMA IF NOT EXISTS geospatial;

-- Grant permissions
GRANT ALL PRIVILEGES ON SCHEMA geospatial TO agri_nexa;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA geospatial TO agri_nexa;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA geospatial TO agri_nexa;