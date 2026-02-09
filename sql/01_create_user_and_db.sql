CREATE USER admin_user WITH PASSWORD '1111';
CREATE DATABASE students_db OWNER admin_user;
GRANT ALL PRIVILEGES ON DATABASE students_db TO admin_user;
