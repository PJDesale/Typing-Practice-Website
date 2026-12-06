CREATE DATABASE IF NOT EXISTS typing_analytics_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE typing_analytics_db;

CREATE TABLE IF NOT EXISTS users (
 user_id BIGINT AUTO_INCREMENT PRIMARY KEY, full_name VARCHAR(120) NOT NULL,
 email VARCHAR(190) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL,
 role ENUM('student','admin') NOT NULL DEFAULT 'student',
 status ENUM('active','inactive') NOT NULL DEFAULT 'active',
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, last_login DATETIME NULL,
 INDEX idx_users_role_status(role,status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS passages (
 passage_id BIGINT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(200) NOT NULL,
 content LONGTEXT NOT NULL, language ENUM('English','Marathi') NOT NULL,
 difficulty ENUM('Beginner','Intermediate','Advanced') NOT NULL,
 created_by BIGINT NULL, source ENUM('admin','ai','pdf','system') DEFAULT 'system',
 is_active BOOLEAN DEFAULT TRUE, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(created_by) REFERENCES users(user_id) ON DELETE SET NULL,
 INDEX idx_passages_filter(language,difficulty,is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS uploaded_pdfs (
 pdf_id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id BIGINT NOT NULL,
 filename VARCHAR(255) NOT NULL, extracted_text LONGTEXT,
 uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS ai_passages (
 ai_passage_id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id BIGINT NOT NULL,
 topic VARCHAR(200), language VARCHAR(30), difficulty VARCHAR(30), word_count INT,
 content LONGTEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS typing_results (
 result_id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id BIGINT NOT NULL,
 passage_id BIGINT NULL, language VARCHAR(30) NOT NULL, difficulty VARCHAR(30) NOT NULL,
 source ENUM('standard','pdf','ai') DEFAULT 'standard', duration_seconds INT NOT NULL,
 gross_wpm DECIMAL(8,2) DEFAULT 0, net_wpm DECIMAL(8,2) DEFAULT 0,
 accuracy DECIMAL(6,2) DEFAULT 0, total_characters INT DEFAULT 0,
 correct_characters INT DEFAULT 0, incorrect_characters INT DEFAULT 0,
 corrected_mistakes INT DEFAULT 0, uncorrected_mistakes INT DEFAULT 0,
 completion_pct DECIMAL(6,2) DEFAULT 0, typed_text LONGTEXT,
 completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE,
 FOREIGN KEY(passage_id) REFERENCES passages(passage_id) ON DELETE SET NULL,
 INDEX idx_results_user_date(user_id,completed_at),
 INDEX idx_results_language_difficulty(language,difficulty)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS user_settings (
 user_id BIGINT PRIMARY KEY, sound_enabled BOOLEAN DEFAULT FALSE,
 backspace_enabled BOOLEAN DEFAULT TRUE, sound_volume DECIMAL(3,2) DEFAULT 0.5,
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS practice_sessions (
 session_id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id BIGINT NOT NULL,
 started_at DATETIME DEFAULT CURRENT_TIMESTAMP, ended_at DATETIME NULL,
 status ENUM('started','completed','abandoned') DEFAULT 'started',
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS achievements (
 achievement_id BIGINT AUTO_INCREMENT PRIMARY KEY, code VARCHAR(80) NOT NULL UNIQUE,
 title VARCHAR(120) NOT NULL, description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS daily_goals (
 goal_id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id BIGINT NOT NULL,
 goal_date DATE NOT NULL, target_minutes INT NOT NULL DEFAULT 15,
 UNIQUE KEY uq_user_goal_date(user_id,goal_date),
 FOREIGN KEY(user_id) REFERENCES users(user_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS admin_activity (
 activity_id BIGINT AUTO_INCREMENT PRIMARY KEY, admin_id BIGINT NOT NULL,
 action VARCHAR(150) NOT NULL, target_user_id BIGINT NULL,
 details TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 FOREIGN KEY(admin_id) REFERENCES users(user_id) ON DELETE CASCADE,
 FOREIGN KEY(target_user_id) REFERENCES users(user_id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE OR REPLACE VIEW vw_student_performance AS
SELECT u.user_id,u.full_name,u.email,COUNT(t.result_id) total_tests,
ROUND(AVG(t.net_wpm),2) average_net_wpm,ROUND(AVG(t.accuracy),2) average_accuracy,
MAX(t.net_wpm) best_net_wpm
FROM users u LEFT JOIN typing_results t ON u.user_id=t.user_id
WHERE u.role='student' GROUP BY u.user_id,u.full_name,u.email;
