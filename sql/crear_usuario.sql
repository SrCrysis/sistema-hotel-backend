CREATE USER IF NOT EXISTS 'sistema_hotel_user'@'localhost' IDENTIFIED BY 'INSANOVICH123';

GRANT ALL PRIVILEGES ON sistema_hotel.* TO 'sistema_hotel_user'@'localhost';

FLUSH PRIVILEGES;