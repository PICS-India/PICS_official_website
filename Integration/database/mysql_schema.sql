-- Optional MySQL database setup script for Integration/
-- Run only if you set DB_ENGINE=mysql in Integration/.env

CREATE DATABASE IF NOT EXISTS pics_database
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE pics_database;

SET time_zone = '+05:30';
