CREATE DATABASE securedb;
\c securedb;

CREATE TABLE users (
  username VARCHAR(50),
  password VARCHAR(64),
  role VARCHAR(20)
);

INSERT INTO users VALUES (
  'admin',
  encode(digest('admin123','sha256'),'hex'),
  'ADMIN'
);
