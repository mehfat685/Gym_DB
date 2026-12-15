USE GymDB;

INSERT INTO Gyms(gym_name)
VALUES
     ('Nordic Fitness'),
     ('Power Gym'),
     ('Fitness 24');

INSERT INTO GymBranches(gym_id,address)
VALUES
     (1,'Malmö Centrum'),
     (1,'Malmö Hyllie'),
     (2,'Lund Norra'),
     (2,'Lund Centrum'),
     (3,'Helsingborg Söder'),
     (3,'Helsingborg Centrum');



SET @hash1 = 'b68e93f5448393859583cb6aa4290e87:14e90b8c8bc125cc3378576ab5e45995f56fc97e57d97dff552373f0d3e4dedd';
SET @hash2 = '44b16581412b95353634c7256521ce1b:d4788cc08fa4b3e7b6f902d9376351531a351498ab91530f3cc9ac9d6ab6146d';
SET @hash3 = '221c7025e58f9ea771a1b3d06c0d6f85:83a81b7f343afeaf8bc17f7a51b3cb0b7349350e4016161b9988be323b678199';
SET @hash4 = '039058828512584cd6647d80f7de518a:201b29a71c06884d2fc87a2b3f78046e8d5212858107744d1b785e8c920e27fa';
SET @hash5 = '8a2f8619651e931e52b01b185cb86ce9:430019194810230ff91421624d08cf372375680177f19c87f90cc5767646bdfc';
SET @hash6 = '4f8a50c75a9254803fce1372f5ed5aba:1823cc1c5eb2f3490c0c6f0e25eb5d583c8bdc65fbcd25c2effae1ea60c16453';
SET @hash7 = '853bc79e090e2acb06a06b6ace4342d0:af482a1bff310ec9552be008d3258ba545395f35fb7f1a0e003359da4af10e60';
SET @hash8 = 'e5e5c8254feea473ee63f85be4a48ea4:11eab1b94040227ae8cb2a10c48b754177e09a5f9550e3c99520cf66e40962fa';
SET @hash9 = '6881041f98bbb8bb2d6853ba2e4a73c1:a34932dce7413a6b638307bad96347df311d7f23ca2448616cfa49755c4d5a8f';
SET @hash10 = '6988109db893a0e4b337a85d6f241648:aaaec69853d4bf87cc246b5e43d670d121a94a1228f702413009a365f46b8cf1';
SET @hash11 = '44e07538a3f51265ecffa5649885aa72:6e0f08970102232f6cae482cf575cbf6e2639748c6c9a2570f35a3ce019c7cbb';
SET @hash12 = 'f1c561319ac09386f18700e4d1194d5f:a322c3d1458912e1cfd7e80f3b26ed6e75d6b24424d99d4feaf68a67af28e950';
SET @hash13 = '56e23af2d90584cb4194867521877554:31473da4831d911b659c8ef2e4c423767de712e69ca9c3761ca9d50538809d5a';
SET @hash14 = '0234bd195f23d8763399df5bcdfeac57:4f26961ccd57cfde7aae1bf90cce5761687aa80d19374a4d33a68a071b9081ad';
SET @hash15 = '875231cabbfab0c83cc90461bdc0045f:a1f6db4cff0ba0ba002e1799d1aa6c7d445b0bfadf8c4f0099495e875e2f49fa';
SET @hash16 = 'e908745e122dfbc6329b44e879eecd14:a71e7bdecf1e4c4e6032befb901d6be55852726f05d9fc58c34264482293753c';
SET @hash17 = 'c4e9cfa573190d9a56a0bab9e103bb7a:b764843c0b3c54f9dc25b32fbe095ee96b1e82c7664c3421ff11e3d8e842f5b1';
SET @hash18 = '28a0f26644375f95c74233f04d86e89f:a9fa620b6ba6bb08a5ae826889f8fc61bcd01689d64797a73d3e01fa473231c7';
SET @hash19 = 'c4bf7ab10fe8f3f1a2c0305d77c0b6cc:65046c6951ce2d0bc3a6674662cf81522043d80184888a0bf9e3587d6beca3fa';
SET @hash20 = 'bad858d282fcf0470ba54150b0c8c068:4e33066b2d6b75f078f34897a33a8623e82419a1684abee78499150a78b014d4';


INSERT INTO Users (
user_id,
full_name,
email,
password_hash,
phone,
role,
branch_id
)
VALUES
     (1,'System Administrator','superadmin@example.com',@hash1,'0700000001','superadmin',null),
     (2,'Erik Andreasson','erik@example.com',@hash2,'0700234567','admin',1),
     (3,'Sara Nilsson','sara@example.com',@hash3,'0700233367','admin',2),
     (4,'Lina Persson','lina@example.com',@hash4,'0700233323','admin',3),
     (5,'Daniel Nilsson','daniel@example.com',@hash5,'0723233367','staff',3),
     (6,'Oscar Nils','oscar@example.com',@hash6,'0740233367','admin',4),
     (7,'Emma Nilsson','emma@example.com',@hash7,'0708233367','admin',5),
     (8,'Amir Hussaini','amir@example.com',@hash8,'0705233367','admin',6),
     (9,'Adam Johansson','adam@example.com',@hash9,'0798233367',DEFAULT,1),
     (10,'Julia Larsson','julia@example.com',@hash10,'0760233367',DEFAULT,2),
     (11,'Omar Ali','omar@example.com',@hash11,'0708233367',DEFAULT,3),
     (12,'Maja Nilsson','maja@example.com',@hash12,'0706233367',DEFAULT,4),
     (13,'Leo Olsson','leo@example.com',@hash13,'0730233367',DEFAULT,5),
     (14,'Layla Ahmad','layla@example.com',@hash14,'0710233367',DEFAULT,6),
     (15,'Nova Andreasson','nova@example.com',@hash15,'0720233367',DEFAULT,1),
     (16,'Noha Berg','noha@example.com',@hash16,'0723233367',DEFAULT,2),
     (17,'Sofia Lund','sofia@example.com',@hash17,'0745233367',DEFAULT,3),
     (18,'Ella EK','ella@example.com',@hash18,'0754233367',DEFAULT,4),
     (19,'David Hassan','david@example.com',@hash19,'0765233367',DEFAULT,5),
     (20,'Nora Lund','nora@example.com',@hash20,'0756233367',DEFAULT,6);


INSERT INTO Members(member_id, user_id,joined_on)
VALUES
    (1,9,'2026-09-01'),
    (2,10,'2026-09-05'),
    (3,11,'2026-09-10'),
    (4,12,'2026-09-15'),
    (5,13,'2026-10-01'),
    (6,14,'2026-10-05'),
    (7,15,'2026-10-12'),
    (8,16,'2026-10-20'),
    (9,17,'2026-11-01'),
    (10,18,'2026-11-10'),
    (11,19,'2026-12-01'),
    (12,20,'2026-12-05');


INSERT INTO TrainingClasses(class_id,class_name)
VALUES
    (1,'Boxing'),
    (2,'Yoga'),
    (3,'Swimming'),
    (4,'Wrestling'),
    (5,'Spinning'),
    (6,'Pilates'),
    (7,'Strength Training'),
    (8,'CrossFit');


INSERT INTO TrainingSessions(
     session_id,
     class_id,
     branch_id,
     starts_at,
     ends_at,
     capacity
)
VALUES
    (1,1,1,
       '2026-12-20 18:00:00',
       '2026-12-20 19:00:00',2),
    (2,2,1,
       '2026-12-21 10:00:00',
       '2026-12-21 11:00:00',15),
    (3,1,1,
       '2026-12-12 18:00:00',
       '2026-12-12 19:00:00',20),
    (4,7,1,
       '2026-12-23 16:00:00',
       '2026-12-23 17:00:00',15),
    (5,1,2,
       '2026-12-20 17:00:00',
       '2026-12-20 18:00:00',20),
    (6,5,2,
       '2026-12-21 14:00:00',
       '2026-12-21 15:00:00',10),
    (7,2,2,
       '2026-12-22 09:00:00',
       '2026-12-22 10:00:00',15),
    (8,3,3,
       '2026-12-20 12:00:00',
       '2026-12-20 13:00:00',10),
    (9,4,3,
       '2026-12-21 18:00:00',
       '2026-12-21 19:30:00',20),

    (10, 3, 4,
        '2026-12-13 12:00:00',
        '2026-12-13 13:00:00', 10),

    (11, 6, 4,
        '2026-12-22 15:00:00',
        '2026-12-22 16:00:00', 12),

    (12, 2, 4,
        '2026-12-23 10:00:00',
        '2026-12-23 11:00:00', 15),

    (13, 1, 5,
        '2026-12-20 19:00:00',
        '2026-12-20 20:00:00', 20),

    (14, 7, 6,
        '2026-12-22 16:00:00',
        '2026-12-22 17:00:00', 15),

    (15, 5, 5,
        '2026-12-24 10:00:00',
        '2026-12-24 11:00:00', 10);


INSERT INTO Bookings(
     member_id,
     session_id,
     booking_status,
     booked_at
)
VALUES
     (1, 1, 'booked', '2026-12-10 09:00:00'),
    (7, 1, 'booked', '2026-12-10 10:00:00'),

    (1, 2, 'booked', '2026-12-10 11:00:00'),
    (7, 2, 'cancelled', '2026-12-10 12:00:00'),

    (1, 3, 'booked', '2026-12-10 13:00:00'),
    (7, 3, 'booked', '2026-12-10 14:00:00'),

    (1, 4, 'booked', '2026-12-10 15:00:00'),

    (2, 5, 'booked', '2026-12-10 09:00:00'),
    (8, 5, 'booked', '2026-12-10 10:00:00'),

    (2, 6, 'booked', '2026-12-10 11:00:00'),
    (8, 6, 'cancelled', '2026-12-10 12:00:00'),

    (2, 7, 'booked', '2026-12-10 13:00:00'),

    (3, 8, 'booked', '2026-12-10 09:00:00'),
    (9, 8, 'booked', '2026-12-10 10:00:00'),

    (3, 9, 'booked', '2026-12-10 11:00:00'),
    (9, 9, 'cancelled', '2026-12-10 12:00:00'),

    (4, 10, 'booked', '2026-12-10 13:00:00'),
    (10, 10, 'booked', '2026-12-10 14:00:00'),

    (4, 11, 'booked', '2026-12-10 09:00:00'),
    (10, 11, 'booked', '2026-12-10 10:00:00'),

    (4, 12, 'booked', '2026-12-10 11:00:00'),

    (5, 13, 'booked', '2026-12-10 09:00:00'),
    (11, 13, 'booked', '2026-12-10 10:00:00'),

    (6, 14, 'booked', '2026-12-10 11:00:00'),
    (12, 14, 'cancelled', '2026-12-10 12:00:00');