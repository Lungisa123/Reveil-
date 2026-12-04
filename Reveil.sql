-- temporary
CREATE TABLE users
(
    "id" INTEGER PRIMARY KEY,
    "name" TEXT NOT NULL,
    "surname" TEXT NOT NULL,
    "email" TEXT NOT NULL UNIQUE,
    "hash" TEXT NOT NULL
);