# Project: Credential Stuffing Detection System
**Project Type**: Portfolio Security Analytics Project  
**Duration**: 2-week sprint  
**Tools**: SQL, Python, SQLite, DB Browser

---

## Task 1: Security Data Analysis & SQL Development
**Priority**: High  
**Estimated Effort**: 3 days

### Description
As a Security Analyst, I need to analyze login patterns to detect credential stuffing attacks using SQL queries.

### Deliverables
- [x] Create database schema for user authentication data
- [x] Develop SQL queries to identify suspicious login patterns
- [x] Document attack patterns and compromised accounts
- [x] Create security metrics dashboard queries

### SQL Analysis Completed
```sql
-- Credential stuffing detection query developed
WITH suspicious_ips AS (
    SELECT ip_address, COUNT(*) as failed_attempts
    FROM login_attempts 
    WHERE successful = 0
    GROUP BY ip_address 
    HAVING COUNT(*) > 10
)
SELECT ip_address, username, attempt_time
FROM login_attempts la
JOIN users u ON la.user_id = u.user_id
JOIN suspicious_ips si ON la.ip_address = si.ip_address
WHERE la.successful = 1;