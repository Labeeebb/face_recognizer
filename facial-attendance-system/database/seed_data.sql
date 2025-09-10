INSERT INTO users (id, username, password, email, created_at) VALUES
(1, 'john_doe', 'hashed_password_1', 'john@example.com', NOW()),
(2, 'jane_smith', 'hashed_password_2', 'jane@example.com', NOW());

INSERT INTO attendance (id, user_id, date, status, created_at) VALUES
(1, 1, '2023-10-01', 'present', NOW()),
(2, 1, '2023-10-02', 'absent', NOW()),
(3, 2, '2023-10-01', 'present', NOW()),
(4, 2, '2023-10-02', 'present', NOW());

INSERT INTO leaves (id, user_id, start_date, end_date, reason, status, created_at) VALUES
(1, 1, '2023-10-05', '2023-10-07', 'Medical Leave', 'approved', NOW()),
(2, 2, '2023-10-10', '2023-10-12', 'Vacation', 'pending', NOW());

INSERT INTO notifications (id, user_id, message, is_read, created_at) VALUES
(1, 1, 'Your attendance has been marked for today.', false, NOW()),
(2, 2, 'Leave request submitted successfully.', false, NOW());

INSERT INTO geofences (id, name, coordinates, created_at) VALUES
(1, 'Office Area', 'POINT(1.234 5.678)', NOW()),
(2, 'Home Area', 'POINT(2.345 6.789)', NOW());