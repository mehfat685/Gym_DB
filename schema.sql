CREATE DATABASE IF NOT EXISTS GymDB;

USE GymDB;

CREATE TABLE IF NOT EXISTS Gyms (
    gym_id INT NOT NULL AUTO_INCREMENT,
    gym_name VARCHAR(100) NOT NULL,

    PRIMARY KEY(gym_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS GymBranches (
    branch_id INT NOT NULL AUTO_INCREMENT,
    gym_id INT NOT NULL,
    address VARCHAR(250) NOT NULL,

    PRIMARY KEY(branch_id),

    CONSTRAINT fk_branches_gyms
        FOREIGN KEY(gym_id)
        REFERENCES Gyms(gym_id)
        ON DELETE RESTRICT
) ENGINE=InnoDB;


CREATE TABLE IF NOT EXISTS Users (
    user_id INT NOT NULL AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'member',
    branch_id INT NULL,

    PRIMARY KEY(user_id),

    CONSTRAINT check_users_role
        CHECK(role IN ('superadmin','admin','staff','member')),

    CONSTRAINT check_user_branch
        CHECK(
            (role = 'superadmin' AND branch_id IS NULL)
            OR
            (role IN ('admin', 'staff', 'member')
                AND branch_id IS NOT NULL)
        ),

    CONSTRAINT fk_users_branches
        FOREIGN KEY (branch_id)
        REFERENCES GymBranches(branch_id)
        ON DELETE RESTRICT

)ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS Members (
    member_id INT NOT NULL AUTO_INCREMENT,
    user_id INT NOT NULL UNIQUE,
    joined_on DATE NOT NULL,

    PRIMARY KEY(member_id),

    CONSTRAINT fk_members_users
        FOREIGN KEY (user_id)
        REFERENCES Users(user_id)
        ON DELETE CASCADE
)ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS TrainingClasses (
    class_id INT NOT NULL AUTO_INCREMENT,
    class_name VARCHAR(100) NOT NULL UNIQUE,

    PRIMARY KEY (class_id)
)ENGINE=InnoDB;


CREATE TABLE IF NOT EXISTS TrainingSessions (
    session_id INT NOT NULL AUTO_INCREMENT,
    class_id INT NOT NULL,
    branch_id INT NOT NULL,
    starts_at DATETIME NOT NULL,
    ends_at DATETIME NOT NULL,
    capacity INT NOT NULL,

    PRIMARY KEY(session_id),

    CONSTRAINT check_sessions_capacity
        CHECK (capacity > 0),

    CONSTRAINT check_session_time
        CHECK(ends_at > starts_at),

    CONSTRAINT fk_sessions_classes
        FOREIGN KEY(class_id)
        REFERENCES TrainingClasses(class_id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_session_branches
        FOREIGN KEY(branch_id)
        REFERENCES GymBranches(branch_id)
        ON DELETE RESTRICT
 ) ENGINE=InnoDB;


CREATE TABLE IF NOT EXISTS Bookings(
    member_id INT NOT NULL,
    session_id INT NOT NULL,
    booking_status VARCHAR(20) NOT NULL DEFAULT'booked',
    booked_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY(member_id,session_id),

    CONSTRAINT check_booking_status
        CHECK(booking_status IN ('booked', 'cancelled')),

    CONSTRAINT fk_bookings_members
        FOREIGN KEY(member_id)
        REFERENCES Members(member_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_booking_sessions
        FOREIGN KEY(session_id)
        REFERENCES TrainingSessions(session_id)
        ON DELETE RESTRICT
)ENGINE=InnoDB;



