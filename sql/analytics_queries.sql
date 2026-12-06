USE typing_analytics_db;
-- Top 10 students by average net WPM (minimum 3 tests)
SELECT u.full_name,AVG(t.net_wpm) avg_wpm,COUNT(*) tests
FROM users u JOIN typing_results t ON u.user_id=t.user_id
WHERE u.role='student' GROUP BY u.user_id HAVING COUNT(*)>=3
ORDER BY avg_wpm DESC LIMIT 10;

-- Students with average accuracy below 80%
SELECT u.full_name,AVG(t.accuracy) avg_accuracy
FROM users u JOIN typing_results t ON u.user_id=t.user_id
GROUP BY u.user_id HAVING AVG(t.accuracy)<80;

-- Daily test count
SELECT DATE(completed_at) test_date,COUNT(*) tests FROM typing_results GROUP BY DATE(completed_at) ORDER BY test_date;

-- Monthly average WPM
SELECT YEAR(completed_at) yr,MONTH(completed_at) mn,AVG(net_wpm) avg_wpm
FROM typing_results GROUP BY YEAR(completed_at),MONTH(completed_at);

-- Language and difficulty comparisons
SELECT language,AVG(net_wpm) avg_wpm,AVG(accuracy) avg_accuracy,COUNT(*) tests
FROM typing_results GROUP BY language;
SELECT difficulty,AVG(net_wpm) avg_wpm,AVG(accuracy) avg_accuracy FROM typing_results GROUP BY difficulty;

-- Most active and recently inactive students
SELECT u.full_name,COUNT(t.result_id) tests FROM users u LEFT JOIN typing_results t ON u.user_id=t.user_id
GROUP BY u.user_id ORDER BY tests DESC;
SELECT u.full_name,MAX(t.completed_at) last_practice FROM users u
LEFT JOIN typing_results t ON u.user_id=t.user_id WHERE u.role='student'
GROUP BY u.user_id HAVING last_practice IS NULL OR last_practice < NOW()-INTERVAL 30 DAY;

-- Example subquery and joins
SELECT * FROM vw_student_performance WHERE total_tests>0 ORDER BY average_net_wpm DESC;
SELECT p.title,COUNT(t.result_id) attempts FROM passages p LEFT JOIN typing_results t ON p.passage_id=t.passage_id GROUP BY p.passage_id;
